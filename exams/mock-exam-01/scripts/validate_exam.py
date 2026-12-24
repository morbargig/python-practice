#!/usr/bin/env python3
"""Check mock-exam structure, metadata, syntax, and unfinished starters."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
EXAM_ROOT = SCRIPT_DIR.parent
REPO_ROOT = EXAM_ROOT.parents[1]
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from exam_lib import load_exam, validate_exam_metadata  # noqa: E402
from starter_policy import require_unfinished_starters  # noqa: E402

REQUIRED_ROOT = (
    "README.md",
    "README.he.md",
    "exam.json",
    "PROGRESS.md",
    "selection.json",
    "manual-grades.json",
)
QUESTION_FILES = ("README.md", "exercise.py", "test_exercise.py")


def fail(message: str) -> int:
    print(f"ERROR: {message}")
    return 1


def main() -> int:
    errors = 0
    for name in REQUIRED_ROOT:
        if not (EXAM_ROOT / name).is_file():
            errors += fail(f"missing {name}")
    exam = load_exam()
    for message in validate_exam_metadata(exam):
        errors += fail(message)
    expect_starters = require_unfinished_starters()
    questions_dir = EXAM_ROOT / "questions"
    for question in exam["questions"]:
        folder = EXAM_ROOT / question["path"]
        if not folder.is_dir():
            errors += fail(f"missing folder {question['path']}")
            continue
        for name in QUESTION_FILES:
            if not (folder / name).is_file():
                errors += fail(f"{question['id']} is missing {name}")
        readme = folder / "README.md"
        if readme.is_file():
            text = readme.read_text(encoding="utf-8")
            if "official Mahat" in text.lower() and "not an official" not in text.lower():
                errors += fail(f"{question['id']} must not present itself as an official exam")
            if f"pytest {folder.relative_to(REPO_ROOT)}" not in text:
                errors += fail(f"{question['id']} README does not show its pytest path")
        exercise = folder / "exercise.py"
        quiz = folder / "quiz_answers.py"
        if exercise.is_file():
            source = exercise.read_text(encoding="utf-8")
            try:
                compile(ast.parse(source), str(exercise), "exec")
            except SyntaxError as error:
                errors += fail(f"{question['id']} exercise.py has invalid syntax: {error}")
            needs_code = any(part["assessment"] == "automated" for part in question["subparts"])
            if (
                expect_starters
                and needs_code
                and not quiz.is_file()
                and "NotImplementedError" not in source
            ):
                errors += fail(f"{question['id']} starter does not raise NotImplementedError")
        test_path = folder / "test_exercise.py"
        if test_path.is_file():
            try:
                compile(ast.parse(test_path.read_text(encoding="utf-8")), str(test_path), "exec")
            except SyntaxError as error:
                errors += fail(f"{question['id']} test_exercise.py has invalid syntax: {error}")
        if question["id"] == "q03":
            if not quiz.is_file():
                errors += fail("q03 is missing quiz_answers.py")
            else:
                quiz_source = quiz.read_text(encoding="utf-8")
                try:
                    compile(ast.parse(quiz_source), str(quiz), "exec")
                except SyntaxError as error:
                    errors += fail(f"q03 quiz_answers.py has invalid syntax: {error}")
                if expect_starters and (
                    '"a": None' not in quiz_source
                    or '"b": None' not in quiz_source
                    or '"c": None' not in quiz_source
                ):
                    errors += fail("q03 quiz_answers.py is missing the unanswered placeholders")
            if (folder / "answer.md").is_file():
                errors += fail("q03 must not keep the retired answer.md file")
        manual = any(part["assessment"] == "manual" for part in question["subparts"])
        answer = folder / "answer.md"
        if manual and not answer.is_file():
            errors += fail(f"{question['id']} is missing answer.md")
        elif manual and expect_starters and "Write your explanation here." not in answer.read_text(encoding="utf-8"):
            errors += fail(f"{question['id']} answer.md is missing the placeholder")
        hebrew = folder / "README.he.md"
        if not hebrew.is_file():
            errors += fail(f"{question['id']} is missing README.he.md")
        if question["id"] == "q08" and test_path.is_file():
            test_text = test_path.read_text(encoding="utf-8")
            if "def _layered" in test_text or "def _is_boundary" in test_text:
                errors += fail("q08 public tests must not publish a complete layered checker")
        if question["id"] == "q10" and exercise.is_file():
            source = exercise.read_text(encoding="utf-8")
            if "is_falling(9521)" in source or "first_falling([12, 41, 21, 9])" in source:
                errors += fail("q10 starter must not print the written trace results")
            if test_path.is_file():
                test_text = test_path.read_text(encoding="utf-8")
                if "9521" in test_text or "9551" in test_text:
                    errors += fail("q10 public tests must not reuse the written trace numbers")
    if not (questions_dir / "q10").is_dir():
        errors += fail("q10 is missing")
    selection = json.loads((EXAM_ROOT / "selection.json").read_text(encoding="utf-8"))
    if selection.get("examId") != "mock-exam-01":
        errors += fail("selection.json examId is incorrect")
    english = (EXAM_ROOT / "README.md").read_text(encoding="utf-8")
    hebrew = (EXAM_ROOT / "README.he.md").read_text(encoding="utf-8")
    if "README.he.md" not in english:
        errors += fail("English README must link to the Hebrew README")
    if "README.md" not in hebrew:
        errors += fail("Hebrew README must link to the English README")
    if "not an official" not in english.lower() and "unofficial" not in english.lower():
        errors += fail("English README must say the exam is unofficial")
    if errors:
        print(f"{errors} exam check(s) failed")
        return 1
    print("Mock exam validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
