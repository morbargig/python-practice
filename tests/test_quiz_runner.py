"""Window-independent tests for the quiz runner.

These stand-ins are not student solutions. The tests do not open Tkinter.
"""

from __future__ import annotations

import io
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from quiz_session import (  # noqa: E402
    QuizSessionError,
    atomic_write_text,
    load_session,
    looks_like_code,
    normalize_user_path,
    open_exercise,
    resolve_exercise_dir,
)
from quiz_terminal import parse_choice, run_terminal  # noqa: E402
from run_quiz import main  # noqa: E402
from tests.quiz import load_answers, unanswered_answers  # noqa: E402
from tests.support import ExerciseNotFinished, expect_quiz  # noqa: E402


QUIZ = {
    "id": "stand-in-quiz",
    "title": "Stand-in quiz",
    "questions": [
        {
            "id": "q1",
            "type": "single-choice",
            "prompt": "Which value is even?\ndef sample():\n    return 4",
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
            "options": {"A": "2", "B": "3", "C": "4", "E": "6"},
        },
    ],
}

EXPECTED = {"q1": "B", "q2": "T", "q3": ["A", "C"]}


def write_quiz(folder: Path, quiz=None, answers=None) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    payload_quiz = quiz if quiz is not None else QUIZ
    (folder / "quiz.json").write_text(
        json.dumps(payload_quiz, indent=2) + "\n",
        encoding="utf-8",
    )
    if answers is None:
        answers = unanswered_answers(payload_quiz)
    (folder / "answers.json").write_text(
        json.dumps(answers, indent=2) + "\n", encoding="utf-8"
    )
    (folder / "exercise.py").write_text("def main():\n    raise NotImplementedError\n", encoding="utf-8")
    return folder


def test_load_valid_quiz(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    assert session.title == "Stand-in quiz"
    assert session.total == 3
    assert session.current_question()["id"] == "q1"
    assert session.payload() == {"q1": None, "q2": None, "q3": None}


def test_invalid_quiz_schema(tmp_path):
    folder = write_quiz(tmp_path, quiz={"id": "bad", "questions": []})
    with pytest.raises(QuizSessionError, match="not valid"):
        load_session(folder)


def test_missing_quiz_json(tmp_path):
    tmp_path.mkdir(exist_ok=True)
    with pytest.raises(QuizSessionError, match="quiz.json is missing"):
        load_session(tmp_path)


def test_load_existing_answers(tmp_path):
    folder = write_quiz(
        tmp_path, answers={"q1": "B", "q2": None, "q3": ["C", "A"]}
    )
    session = load_session(folder)
    assert session.answers["q1"] == "B"
    assert session.answers["q2"] is None
    assert session.answers["q3"] == ["A", "C"]
    session.go_to(2)
    assert session.current_choice() == ["A", "C"]


def test_resume_does_not_reset_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "D", "q2": "F", "q3": ["E"]})
    session = load_session(folder)
    session.save()
    saved = load_answers(folder / "answers.json")
    assert saved == {"q1": "D", "q2": "F", "q3": ["E"]}


def test_save_single_choice(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("B")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_save_multiple_select(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.go_to(2)
    session.toggle_multiple("C")
    session.toggle_multiple("A")
    session.save()
    assert load_answers(folder / "answers.json")["q3"] == ["A", "C"]


def test_save_true_false(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.go_to(1)
    session.choose_single("T")
    session.save()
    assert load_answers(folder / "answers.json")["q2"] == "T"


def test_unanswered_questions_stay_null(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("A")
    session.save()
    saved = load_answers(folder / "answers.json")
    assert saved["q1"] == "A"
    assert saved["q2"] is None
    assert saved["q3"] is None


def test_invalid_option_id_is_rejected(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    with pytest.raises(QuizSessionError, match="invalid option"):
        session.choose_single("Z")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] is None


def test_invalid_saved_option_does_not_overwrite(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "Z", "q2": None, "q3": None})
    before = (folder / "answers.json").read_text(encoding="utf-8")
    with pytest.raises(QuizSessionError, match="invalid option"):
        load_session(folder)
    assert (folder / "answers.json").read_text(encoding="utf-8") == before


def test_atomic_file_saving(tmp_path):
    path = tmp_path / "answers.json"
    path.write_text('{"q1": null}\n', encoding="utf-8")
    atomic_write_text(path, '{"q1": "B"}\n')
    assert path.read_text(encoding="utf-8") == '{"q1": "B"}\n'
    leftovers = list(tmp_path.glob("answers.json.*.tmp"))
    assert leftovers == []


def test_interrupted_save_keeps_original(tmp_path, monkeypatch):
    path = tmp_path / "answers.json"
    original = '{"q1": null}\n'
    path.write_text(original, encoding="utf-8")

    def boom(src, dst):
        raise OSError("disk full")

    monkeypatch.setattr(os, "replace", boom)
    with pytest.raises(OSError, match="disk full"):
        atomic_write_text(path, '{"q1": "B"}\n')
    assert path.read_text(encoding="utf-8") == original
    leftovers = list(tmp_path.glob("answers.json.*.tmp"))
    assert leftovers == []


def test_does_not_modify_quiz_or_exercise(tmp_path):
    folder = write_quiz(tmp_path)
    quiz_before = (folder / "quiz.json").read_text(encoding="utf-8")
    exercise_before = (folder / "exercise.py").read_text(encoding="utf-8")
    session = load_session(folder)
    session.choose_single("B")
    session.save()
    assert (folder / "quiz.json").read_text(encoding="utf-8") == quiz_before
    assert (folder / "exercise.py").read_text(encoding="utf-8") == exercise_before


def test_answers_file_has_no_correct_choices(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    session.choose_single("A")
    session.save()
    text = (folder / "answers.json").read_text(encoding="utf-8")
    assert "correct" not in text
    assert "expected" not in text


def test_option_ids_are_stable_and_not_positional(tmp_path):
    quiz = json.loads(json.dumps(QUIZ))
    quiz["questions"][0]["options"] = {"D": "first", "B": "second", "A": "third"}
    folder = write_quiz(tmp_path, quiz=quiz, answers={"q1": None, "q2": None, "q3": None})
    session = load_session(folder)
    session.choose_single("D")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "D"


def test_windows_paths(tmp_path, monkeypatch):
    folder = write_quiz(tmp_path / "exam folder")
    windows = str(folder).replace("/", "\\")
    resolved = resolve_exercise_dir(windows, cwd=tmp_path)
    assert resolved == folder.resolve()
    session = open_exercise(windows, cwd=tmp_path)
    session.choose_single("B")
    session.save()
    assert load_answers(folder / "answers.json")["q1"] == "B"
    mixed = normalize_user_path(r"practices\01-python-basics\01-variables\exercises\07-explain-a-clear-name")
    assert mixed.as_posix().endswith("07-explain-a-clear-name")


def test_terminal_fallback_saves_choices(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    stdin = io.StringIO("B\nn\nT\nn\nA,C\nq\n")
    stdout = io.StringIO()
    assert run_terminal(session, stdin=stdin, stdout=stdout) == 0
    saved = load_answers(folder / "answers.json")
    assert saved == {"q1": "B", "q2": "T", "q3": ["A", "C"]}
    output = stdout.getvalue()
    assert "Question 1 of 3" in output
    assert "Which value is even?" in output
    assert "Saved answers" in output
    assert "answer key" in output.lower()
    assert "B. 4" not in output or "Current choice" in output


def test_terminal_rejects_invalid_option(tmp_path):
    folder = write_quiz(tmp_path)
    session = load_session(folder)
    with pytest.raises(QuizSessionError, match="invalid option"):
        parse_choice(session, "Z")


def test_cli_missing_quiz(tmp_path, capsys):
    code = main([str(tmp_path), "--terminal"])
    assert code == 1
    err = capsys.readouterr().err
    assert "quiz.json is missing" in err


def test_cli_terminal_mode(tmp_path, monkeypatch):
    folder = write_quiz(tmp_path)
    answers = iter(["B", "q"])
    monkeypatch.setattr("builtins.input", lambda: next(answers))
    code = main([str(folder), "--terminal"])
    assert code == 0
    assert load_answers(folder / "answers.json")["q1"] == "B"


def test_pytest_grades_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "B", "q2": "T", "q3": ["A", "C"]})
    expect_quiz(folder, EXPECTED)


def test_pytest_fails_wrong_saved_answers(tmp_path):
    folder = write_quiz(tmp_path, answers={"q1": "A", "q2": "T", "q3": ["A", "C"]})
    with pytest.raises(AssertionError, match="not correct"):
        expect_quiz(folder, EXPECTED)


def test_pytest_unfinished_saved_answers(tmp_path):
    folder = write_quiz(tmp_path)
    with pytest.raises(ExerciseNotFinished, match="not finished"):
        expect_quiz(folder, EXPECTED)


def test_code_prompt_keeps_newlines():
    prompt = "Which value is even?\ndef sample():\n    return 4"
    assert "\n" in prompt
    assert looks_like_code("    return 4")
    assert looks_like_code("digit_product(2)")


def test_run_quiz_script_help():
    script = ROOT / "scripts" / "run_quiz.py"
    assert script.is_file()
