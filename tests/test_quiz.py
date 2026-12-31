"""Grade the shared quiz helper with stand-in quizzes.

These stand-ins are not student solutions.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from tests.quiz import (
    QuizError,
    grade_quiz,
    load_answers,
    load_quiz,
    unanswered_answers,
    validate_quiz,
)
from tests.support import ExerciseNotFinished, expect_quiz, expect_quiz_question


QUIZ = {
    "id": "stand-in-quiz",
    "title": "Stand-in quiz",
    "questions": [
        {
            "id": "q1",
            "type": "single-choice",
            "prompt": "Which value is even?",
            "options": {"A": "3", "B": "4", "C": "5", "D": "7"},
        },
        {
            "id": "q2",
            "type": "true-false",
            "prompt": "0 is an integer.",
            "options": {"T": "True", "F": "False"},
        },
        {
            "id": "q3",
            "type": "multiple-select",
            "prompt": "Select every even value.",
            "options": {"A": "2", "B": "3", "C": "4", "D": "5"},
        },
    ],
}

EXPECTED = {"q1": "B", "q2": "T", "q3": ["A", "C"]}


def write_quiz(folder: Path, quiz=None, answers=None) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "quiz.json").write_text(
        json.dumps(quiz if quiz is not None else QUIZ, indent=2) + "\n",
        encoding="utf-8",
    )
    payload = unanswered_answers(quiz if quiz is not None else QUIZ) if answers is None else answers
    (folder / "answers.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return folder


def test_valid_quiz_has_no_errors():
    assert validate_quiz(QUIZ) == []


def test_empty_quiz_fails_validation():
    errors = validate_quiz({"id": "empty", "questions": []})
    assert errors


def test_duplicate_question_ids_fail_validation():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["questions"][1]["id"] = "q1"
    errors = validate_quiz(quiz)
    assert any("duplicate" in item for item in errors)


def test_unexpected_quiz_fields_fail_validation():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["answer"] = "B"
    errors = validate_quiz(quiz)
    assert any("unexpected" in item for item in errors)


def test_quiz_context_fields_are_allowed():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"code": "def sample():\n    return 4\n"}
    quiz["questions"][0]["context"] = {"text": "Read the function."}
    assert validate_quiz(quiz) == []


def test_context_cannot_set_code_and_code_file():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"code": "print(1)\n", "codeFile": "context.py"}
    errors = validate_quiz(quiz)
    assert any("code and codeFile" in item for item in errors)


def test_context_path_cannot_leave_the_exercise_folder():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": "../secret.py"}
    errors = validate_quiz(quiz)
    assert any("exercise folder" in item for item in errors)


def test_windows_context_path_cannot_leave_the_exercise_folder():
    quiz = json.loads(json.dumps(QUIZ))
    quiz["context"] = {"codeFile": r"..\secret.py"}
    errors = validate_quiz(quiz)
    assert any("exercise folder" in item for item in errors)
    quiz["context"] = {"codeFile": r"C:\temp\secret.py"}
    errors = validate_quiz(quiz)
    assert any("exercise folder" in item for item in errors)


def test_correct_answers_pass():
    report = grade_quiz(QUIZ, {"q1": "B", "q2": "T", "q3": ["C", "A"]}, EXPECTED)
    assert report["correct"] == 3
    assert report["incorrect"] == 0
    assert report["unanswered"] == 0
    assert report["complete"] is True


def test_wrong_answer_is_incorrect():
    report = grade_quiz(QUIZ, {"q1": "A", "q2": "T", "q3": ["A", "C"]}, EXPECTED)
    assert report["incorrect"] == 1
    assert report["complete"] is False


def test_missing_answer_is_unanswered():
    report = grade_quiz(QUIZ, {"q1": "B", "q2": None, "q3": ["A", "C"]}, EXPECTED)
    assert report["unanswered"] == 1
    assert report["complete"] is False


def test_invalid_option_is_rejected():
    with pytest.raises(QuizError, match="invalid option"):
        grade_quiz(QUIZ, {"q1": "Z", "q2": "T", "q3": ["A", "C"]}, EXPECTED)


def test_unexpected_answer_ids_are_rejected():
    with pytest.raises(QuizError, match="unexpected question ids"):
        grade_quiz(QUIZ, {"q1": "B", "q2": "T", "q3": ["A", "C"], "q9": "A"}, EXPECTED)


def test_multiple_select_is_order_independent():
    report = grade_quiz(QUIZ, {"q1": "B", "q2": "T", "q3": ["C", "A"]}, EXPECTED)
    assert report["questions"][2]["status"] == "correct"


def test_invalid_json_has_a_helpful_error(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(QuizError, match="not valid JSON"):
        load_answers(path)


def test_malformed_quiz_file_fails(tmp_path):
    path = tmp_path / "quiz.json"
    path.write_text(json.dumps({"id": "x", "questions": []}), encoding="utf-8")
    with pytest.raises(QuizError, match="not valid"):
        load_quiz(path)


def test_expect_quiz_passes_for_correct_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "B", "q2": "T", "q3": ["A", "C"]})
    expect_quiz(folder, EXPECTED)


def test_expect_quiz_fails_for_wrong_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "A", "q2": "T", "q3": ["A", "C"]})
    with pytest.raises(AssertionError, match="not correct"):
        expect_quiz(folder, EXPECTED)


def test_expect_quiz_unfinished_is_unresolved(tmp_path):
    folder = write_quiz(tmp_path)
    with pytest.raises(ExerciseNotFinished, match="not finished"):
        expect_quiz(folder, EXPECTED)


def test_expect_quiz_question_grades_one_item(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "B", "q2": None, "q3": None})
    expect_quiz_question(folder, "q1", "B")
    with pytest.raises(ExerciseNotFinished):
        expect_quiz_question(folder, "q2", "T")
