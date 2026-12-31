#!/usr/bin/env python3
"""Check one topic-specific recursion exam. This does not grade answers."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

EXAM_ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> int:
    print(f"ERROR: {message}")
    return 1


def main() -> int:
    errors = 0
    meta_path = EXAM_ROOT / "exam-meta.json"
    if not meta_path.is_file():
        return fail("missing exam-meta.json")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if meta.get("id") != EXAM_ROOT.name:
        errors += fail("exam-meta.json id must match the folder name")
    if meta.get("official") is not False:
        errors += fail("the exam must not be marked official")
    if meta.get("topicExam") is not True:
        errors += fail("the exam must be marked as a topic exam")
    questions = meta.get("questions") or []
    total = sum(item.get("points", 0) for item in questions)
    if total != meta.get("totalPoints"):
        errors += fail("question points must add to totalPoints")
    readme = (EXAM_ROOT / "README.md").read_text(encoding="utf-8")
    if "not an official" not in readme.lower():
        errors += fail("README must say the exam is unofficial")
    if "complete 97103" not in readme.lower() and "not a complete" not in readme.lower():
        errors += fail("README must say this is not a complete 97103 paper")
    for question in questions:
        folder = EXAM_ROOT / question["path"]
        title = question.get("title") or ""
        for name in ("README.md", "exercise.py", "test_exercise.py"):
            if not (folder / name).is_file():
                errors += fail(f"{question['id']} is missing {name}")
        qreadme = (folder / "README.md").read_text(encoding="utf-8") if (folder / "README.md").is_file() else ""
        if title and title not in qreadme:
            errors += fail(f"{question['id']} README title does not match exam-meta.json")
        if title and title not in readme:
            errors += fail(f"exam README does not list {title}")
        exercise = folder / "exercise.py"
        if exercise.is_file():
            source = exercise.read_text(encoding="utf-8")
            try:
                ast.parse(source)
            except SyntaxError as error:
                errors += fail(f"{question['id']} exercise.py has invalid syntax: {error}")
        test_path = folder / "test_exercise.py"
        if test_path.is_file():
            try:
                ast.parse(test_path.read_text(encoding="utf-8"))
            except SyntaxError as error:
                errors += fail(f"{question['id']} test_exercise.py has invalid syntax: {error}")
        quiz = folder / "quiz.json"
        answers = folder / "answers.json"
        needs_quiz = "| Assessment | Automated |" in qreadme and quiz.is_file() or "| Assessment | Manual |" in qreadme
        if (folder / "answer.md").is_file():
            errors += fail(f"{question['id']} still has the retired answer.md file")
        if quiz.is_file() or answers.is_file() or "quiz.json" in qreadme:
            if not quiz.is_file():
                errors += fail(f"{question['id']} is missing quiz.json")
            if not answers.is_file():
                errors += fail(f"{question['id']} is missing answers.json")
            elif "null" not in answers.read_text(encoding="utf-8"):
                errors += fail(f"{question['id']} answers.json is missing the unanswered placeholders")
            if "answers.json" not in qreadme:
                errors += fail(f"{question['id']} README does not tell the student to use answers.json")
        lowered = qreadme.lower()
        for leak in ("the returned value is", "answer key", "instructor solution"):
            if leak in lowered:
                errors += fail(f"{question['id']} README looks like it leaks an answer")
    if errors:
        print(f"{errors} exam check(s) failed")
        return 1
    print("Recursion exam validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
