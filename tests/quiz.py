"""Load, validate, and grade repository quizzes.

Student-facing quiz.json files list questions and options. They do not
store the correct choices. answers.json is the student submission.

Public practice and exam tests store the expected choices so they can
grade correctness. A reader of those test files can see the choices.
They are not hidden.
"""

from __future__ import annotations

import json
from pathlib import Path

QUESTION_TYPES = frozenset({"single-choice", "multiple-select", "true-false"})
QUIZ_FIELDS = frozenset({"id", "title", "questions"})
QUESTION_FIELDS = frozenset({"id", "type", "prompt", "options"})
TRUE_FALSE_OPTIONS = {"T": "True", "F": "False"}


class QuizError(ValueError):
    """A quiz file or an answers file is not valid."""


def _read_json(path: Path, label: str):
    if not path.is_file():
        raise QuizError(f"{label} is missing: {path.name}")
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise QuizError(f"{label} could not be read: {error}") from error
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise QuizError(
            f"{label} is not valid JSON. Check commas, quotes, and brackets.\n"
            f"{error}"
        ) from error


def _reject_extra_fields(data: dict, allowed: frozenset[str], label: str) -> None:
    extra = sorted(set(data) - allowed)
    if extra:
        raise QuizError(f"{label} has unexpected fields: {', '.join(extra)}")


def validate_quiz(quiz: dict) -> list[str]:
    """Return validation errors for one quiz object. An empty list means valid."""
    errors = []
    if not isinstance(quiz, dict):
        return ["quiz must be a JSON object"]
    extra = sorted(set(quiz) - QUIZ_FIELDS)
    if extra:
        errors.append(f"quiz has unexpected fields: {', '.join(extra)}")
    quiz_id = quiz.get("id")
    if not isinstance(quiz_id, str) or not quiz_id.strip():
        errors.append("quiz id must be a non-empty string")
    title = quiz.get("title")
    if title is not None and (not isinstance(title, str) or not title.strip()):
        errors.append("quiz title must be a non-empty string when present")
    questions = quiz.get("questions")
    if not isinstance(questions, list) or not questions:
        errors.append("quiz must contain at least one question")
        return errors
    seen = set()
    for index, question in enumerate(questions, start=1):
        label = f"question {index}"
        if not isinstance(question, dict):
            errors.append(f"{label} must be a JSON object")
            continue
        extra_q = sorted(set(question) - QUESTION_FIELDS)
        if extra_q:
            errors.append(f"{label} has unexpected fields: {', '.join(extra_q)}")
        qid = question.get("id")
        if not isinstance(qid, str) or not qid.strip():
            errors.append(f"{label} id must be a non-empty string")
        elif qid in seen:
            errors.append(f"duplicate question id: {qid}")
        else:
            seen.add(qid)
            label = f"question {qid}"
        qtype = question.get("type")
        if qtype not in QUESTION_TYPES:
            errors.append(f"{label} has unknown type {qtype!r}")
        prompt = question.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            errors.append(f"{label} prompt must be a non-empty string")
        options = question.get("options")
        if qtype == "true-false":
            if options is None:
                continue
            if options != TRUE_FALSE_OPTIONS:
                errors.append(f"{label} true-false options must be T and F")
            continue
        if not isinstance(options, dict) or len(options) < 2:
            errors.append(f"{label} must have at least two options")
            continue
        for key, value in options.items():
            if not isinstance(key, str) or not key.strip():
                errors.append(f"{label} option ids must be non-empty strings")
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{label} option {key!r} must be a non-empty string")
        if len(options) != len(set(options)):
            errors.append(f"{label} option ids must be unique")
    return errors


def load_quiz(path: Path) -> dict:
    quiz = _read_json(Path(path), "quiz.json")
    errors = validate_quiz(quiz)
    if errors:
        raise QuizError("quiz.json is not valid:\n- " + "\n- ".join(errors))
    return quiz


def question_map(quiz: dict) -> dict[str, dict]:
    return {item["id"]: item for item in quiz["questions"]}


def option_ids(question: dict) -> set[str]:
    if question["type"] == "true-false":
        return set(TRUE_FALSE_OPTIONS)
    return set(question["options"])


def load_answers(path: Path) -> dict:
    data = _read_json(Path(path), "answers.json")
    if not isinstance(data, dict):
        raise QuizError("answers.json must be a JSON object of question ids to choices.")
    return data


def normalize_choice(question: dict, value):
    """Return a comparable choice, None if unanswered, or raise QuizError."""
    qtype = question["type"]
    allowed = option_ids(question)
    if value is None:
        return None
    if qtype == "multiple-select":
        if not isinstance(value, list):
            raise QuizError(
                f"Question {question['id']} needs a list of option ids, such as [\"A\", \"C\"]."
            )
        if not value:
            return None
        cleaned = []
        seen = set()
        for item in value:
            if not isinstance(item, str) or item not in allowed:
                raise QuizError(
                    f"Question {question['id']} has an invalid option: {item!r}."
                )
            if item in seen:
                raise QuizError(
                    f"Question {question['id']} repeats option {item}."
                )
            seen.add(item)
            cleaned.append(item)
        return frozenset(cleaned)
    if not isinstance(value, str) or value not in allowed:
        raise QuizError(
            f"Question {question['id']} has an invalid option: {value!r}."
        )
    return value


def expected_choice(question: dict, expected):
    qtype = question["type"]
    if qtype == "multiple-select":
        if not isinstance(expected, (list, tuple, set, frozenset)) or not expected:
            raise QuizError(
                f"Question {question['id']} is missing a multiple-select key."
            )
        allowed = option_ids(question)
        cleaned = []
        for item in expected:
            if item not in allowed:
                raise QuizError(
                    f"Question {question['id']} key has an invalid option: {item!r}."
                )
            cleaned.append(item)
        if len(cleaned) != len(set(cleaned)):
            raise QuizError(f"Question {question['id']} key repeats an option.")
        if len(set(cleaned)) < 2:
            raise QuizError(
                f"Question {question['id']} multiple-select key needs at least two options."
            )
        return frozenset(cleaned)
    allowed = option_ids(question)
    if expected not in allowed:
        raise QuizError(
            f"Question {question['id']} key has an invalid option: {expected!r}."
        )
    return expected


def grade_quiz(quiz: dict, answers: dict, expected: dict) -> dict:
    """Grade answers against expected choices.

    Missing answers count as unanswered. Extra answer ids are rejected.
    """
    errors = validate_quiz(quiz)
    if errors:
        raise QuizError("quiz.json is not valid:\n- " + "\n- ".join(errors))
    questions = question_map(quiz)
    extra = sorted(set(answers) - set(questions))
    if extra:
        raise QuizError(
            "answers.json has unexpected question ids: " + ", ".join(extra)
        )
    missing_keys = sorted(set(questions) - set(expected))
    if missing_keys:
        raise QuizError(
            "The quiz key is missing questions: " + ", ".join(missing_keys)
        )
    extra_keys = sorted(set(expected) - set(questions))
    if extra_keys:
        raise QuizError(
            "The quiz key has unexpected questions: " + ", ".join(extra_keys)
        )
    results = []
    correct = incorrect = unanswered = 0
    for question in quiz["questions"]:
        qid = question["id"]
        key = expected_choice(question, expected[qid])
        raw = answers.get(qid, None)
        try:
            choice = normalize_choice(question, raw)
        except QuizError:
            raise
        status = "unanswered"
        if choice is None:
            unanswered += 1
        elif choice == key:
            status = "correct"
            correct += 1
        else:
            status = "incorrect"
            incorrect += 1
        results.append({"id": qid, "status": status})
    total = len(quiz["questions"])
    return {
        "correct": correct,
        "incorrect": incorrect,
        "unanswered": unanswered,
        "total": total,
        "questions": results,
        "complete": unanswered == 0 and incorrect == 0,
    }


def unanswered_answers(quiz: dict) -> dict:
    answers = {}
    for question in quiz["questions"]:
        answers[question["id"]] = None
    return answers
