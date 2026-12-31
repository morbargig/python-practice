"""Load a quiz, keep student choices, and save answers.json.

This module does not open a window. The Tkinter window and the terminal
fallback both use it. It reuses the quiz schema and validators from
tests.quiz. It does not grade answers and it does not store correct
choices.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tests.quiz import (  # noqa: E402
    TRUE_FALSE_OPTIONS,
    QuizError,
    load_answers,
    load_context_block,
    load_quiz,
    merge_context,
    normalize_choice,
    unanswered_answers,
)


class QuizSessionError(ValueError):
    """The quiz runner cannot open or save this exercise."""


def normalize_user_path(raw: str) -> Path:
    """Turn a student path into a Path. Accept Windows and POSIX separators."""
    text = str(raw).strip().strip('"').strip("'")
    if not text:
        raise QuizSessionError("Give the exercise folder path.")
    if os.sep != "\\" and "\\" in text:
        text = text.replace("\\", "/")
    return Path(text)


def resolve_exercise_dir(raw: str, cwd: Path | None = None) -> Path:
    """Find the exercise folder from a relative, absolute, or Windows path."""
    given = normalize_user_path(raw)
    candidates = []
    if given.is_absolute():
        candidates.append(given)
    else:
        base = Path.cwd() if cwd is None else Path(cwd)
        candidates.append(base / given)
        candidates.append(ROOT / given)
    seen = set()
    for candidate in candidates:
        path = candidate
        if path.is_file() and path.name == "quiz.json":
            path = path.parent
        try:
            resolved = path.resolve()
        except OSError:
            resolved = path
        key = str(resolved)
        if key in seen:
            continue
        seen.add(key)
        if resolved.is_dir():
            return resolved
    raise QuizSessionError(f"Exercise folder not found: {raw}")


def answers_path(exercise_dir: Path) -> Path:
    return Path(exercise_dir) / "answers.json"


def quiz_path(exercise_dir: Path) -> Path:
    return Path(exercise_dir) / "quiz.json"


def option_items(question: dict) -> list[tuple[str, str]]:
    """Return option ids and labels in the quiz file order."""
    if question["type"] == "true-false":
        options = question.get("options") or TRUE_FALSE_OPTIONS
        return [(key, options[key]) for key in TRUE_FALSE_OPTIONS]
    return list(question["options"].items())


def looks_like_code(text: str) -> bool:
    sample = text.strip()
    if not sample:
        return False
    if "\n" in text:
        return True
    if sample.startswith(("def ", "return ", "if ", "for ", "while ", "class ")):
        return True
    if "`" in sample:
        return True
    if "(" in sample and ")" in sample:
        return True
    return False


def atomic_write_text(path: Path, text: str) -> None:
    """Write text so a crash cannot leave a half-written answers.json."""
    path = Path(path)
    directory = path.parent
    directory.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=str(directory),
    )
    replaced = False
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
        replaced = True
    finally:
        if not replaced:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass


def dump_answers(answers: dict) -> str:
    return json.dumps(answers, indent=2, ensure_ascii=False) + "\n"


def serialize_choice(question: dict, value):
    """Store one choice in the answers.json schema. Unanswered stays null."""
    if value is None:
        return None
    if question["type"] == "multiple-select":
        if not value:
            return None
        allowed = [item[0] for item in option_items(question)]
        chosen = []
        seen = set()
        for option_id in value:
            if option_id not in allowed:
                raise QuizSessionError(
                    f"Question {question['id']} has an invalid option: {option_id!r}."
                )
            if option_id in seen:
                continue
            seen.add(option_id)
            chosen.append(option_id)
        ordered = [option_id for option_id in allowed if option_id in seen]
        return ordered or None
    allowed = {item[0] for item in option_items(question)}
    if value not in allowed:
        raise QuizSessionError(
            f"Question {question['id']} has an invalid option: {value!r}."
        )
    return value


class QuizSession:
    """One open quiz. Choices stay in memory until save() writes answers.json."""

    def __init__(self, exercise_dir: Path, quiz: dict, answers: dict):
        self.exercise_dir = Path(exercise_dir)
        self.quiz = quiz
        self.answers = answers
        self.index = 0
        self.last_saved = None
        self.quiz_context = load_context_block(self.exercise_dir, quiz.get("context"))
        self.question_contexts = {}
        for question in quiz["questions"]:
            self.question_contexts[question["id"]] = load_context_block(
                self.exercise_dir, question.get("context")
            )

    @property
    def questions(self) -> list[dict]:
        return self.quiz["questions"]

    @property
    def title(self) -> str:
        title = self.quiz.get("title")
        if isinstance(title, str) and title.strip():
            return title.strip()
        return self.quiz["id"]

    @property
    def total(self) -> int:
        return len(self.questions)

    def current_question(self) -> dict:
        return self.questions[self.index]

    def question_number(self) -> int:
        return self.index + 1

    def current_choice(self):
        return self.answers.get(self.current_question()["id"])

    def current_context(self) -> dict:
        question = self.current_question()
        return merge_context(
            self.quiz_context,
            self.question_contexts.get(question["id"], {"text": "", "code": ""}),
        )

    def answered_count(self) -> int:
        count = 0
        for question in self.questions:
            if self.answers.get(question["id"]) is not None:
                count += 1
        return count

    def is_complete(self) -> bool:
        return self.answered_count() == self.total

    def status_text(self) -> str:
        answered = self.answered_count()
        if self.current_choice() is None:
            state = "Unanswered"
        else:
            state = "Saved" if self.last_saved is not None else "Chosen"
        if self.is_complete():
            state = "Completed" if self.last_saved is not None else state
        return f"{state}. {answered} of {self.total} answered."

    def progress_text(self) -> str:
        return f"Question {self.question_number()} of {self.total}"

    def payload(self) -> dict:
        payload = {}
        for question in self.questions:
            payload[question["id"]] = serialize_choice(
                question, self.answers.get(question["id"])
            )
        return payload

    def set_choice(self, value) -> None:
        question = self.current_question()
        stored = serialize_choice(question, value)
        self.answers[question["id"]] = stored

    def choose_single(self, option_id: str) -> None:
        question = self.current_question()
        if question["type"] == "multiple-select":
            raise QuizSessionError(
                f"Question {question['id']} needs one or more option ids."
            )
        self.set_choice(option_id)

    def toggle_multiple(self, option_id: str) -> None:
        question = self.current_question()
        if question["type"] != "multiple-select":
            raise QuizSessionError(
                f"Question {question['id']} needs exactly one option id."
            )
        current = list(self.answers.get(question["id"]) or [])
        if option_id in current:
            current = [item for item in current if item != option_id]
        else:
            current.append(option_id)
        self.set_choice(current)

    def go_to(self, index: int) -> None:
        if index < 0 or index >= self.total:
            raise QuizSessionError("That question number is outside this quiz.")
        self.index = index

    def go_next(self) -> bool:
        if self.index + 1 >= self.total:
            return False
        self.index += 1
        return True

    def go_previous(self) -> bool:
        if self.index <= 0:
            return False
        self.index -= 1
        return True

    def save(self) -> Path:
        path = answers_path(self.exercise_dir)
        atomic_write_text(path, dump_answers(self.payload()))
        self.last_saved = path
        return path


def _load_existing_answers(exercise_dir: Path, quiz: dict) -> dict:
    path = answers_path(exercise_dir)
    answers = unanswered_answers(quiz)
    if not path.is_file():
        return answers
    try:
        raw = load_answers(path)
    except QuizError as error:
        raise QuizSessionError(str(error)) from error
    extra = sorted(set(raw) - set(answers))
    if extra:
        raise QuizSessionError(
            "answers.json has unexpected question ids: " + ", ".join(extra)
        )
    questions = {item["id"]: item for item in quiz["questions"]}
    for qid, question in questions.items():
        if qid not in raw:
            continue
        try:
            choice = normalize_choice(question, raw[qid])
        except QuizError as error:
            raise QuizSessionError(str(error)) from error
        if choice is None:
            answers[qid] = None
        elif question["type"] == "multiple-select":
            answers[qid] = serialize_choice(question, list(choice))
        else:
            answers[qid] = choice
    return answers


def load_session(exercise_dir: Path | str) -> QuizSession:
    folder = Path(exercise_dir)
    quiz_file = quiz_path(folder)
    if not folder.is_dir():
        raise QuizSessionError(f"Exercise folder not found: {folder}")
    if not quiz_file.is_file():
        raise QuizSessionError(f"quiz.json is missing: {quiz_file}")
    try:
        quiz = load_quiz(quiz_file)
    except QuizError as error:
        raise QuizSessionError(str(error)) from error
    answers = _load_existing_answers(folder, quiz)
    return QuizSession(folder, quiz, answers)


def open_exercise(raw_path: str, cwd: Path | None = None) -> QuizSession:
    folder = resolve_exercise_dir(raw_path, cwd=cwd)
    return load_session(folder)
