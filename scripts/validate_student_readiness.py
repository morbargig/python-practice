#!/usr/bin/env python3
"""Check published exercises for deterministic student-readiness errors.

This script checks structure, links, names, exam totals, and obvious
documentation mismatches. It does not grade student answers. It does not
prove that prose is understandable. A human review still uses
docs/student-readiness-checklist.md.

Unfinished starters are valid. Quiz activities use quiz.json and answers.json.
"""

from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
SOLUTION_MARKERS = (
    "SOLUTION:",
    "ANSWER KEY",
    "instructor solution",
    "reference solution",
)
BEGINNER_PYTEST = "python -m pytest practices/01-python-basics challenges"


def fail(errors, message):
    errors.append(message)
    print(f"ERROR: {message}")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def published_exercises(metadata):
    exercises = []
    for subject in metadata["subjects"]:
        if subject.get("status") == "planned":
            continue
        exercises.extend(subject.get("exercises") or [])
    exercises.extend(metadata.get("challenges") or [])
    return exercises


def check_markdown_links(errors):
    for path in ROOT.rglob("*.md"):
        if ".venv" in path.parts or ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for label, target in LINK.findall(text):
            target = target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.partition("#")[0]
            if not path_part:
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                fail(errors, f"{path.relative_to(ROOT)} links to missing {target}")
            if "study-guide.md" in label and Path(path_part).name != "study-guide.md":
                fail(
                    errors,
                    f"{path.relative_to(ROOT)} labels a link as study-guide.md but points to {target}",
                )


def check_beginner_commands(errors):
    getting_started = (ROOT / "docs/getting-started.md").read_text(encoding="utf-8")
    if BEGINNER_PYTEST in getting_started:
        fail(
            errors,
            "docs/getting-started.md still runs the whole challenges folder for Python Basics",
        )
    if "python -m pytest practices/01-python-basics\n" not in getting_started and (
        "python -m pytest practices/01-python-basics`" not in getting_started
    ):
        if "python -m pytest practices/01-python-basics" not in getting_started:
            fail(errors, "docs/getting-started.md is missing the Python Basics pytest command")


def defined_functions(source):
    tree = ast.parse(source)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            names.add(node.name)
        if isinstance(node, ast.ClassDef):
            names.add(node.name)
            for item in node.body:
                if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    names.add(item.name)
                    names.add(f"{node.name}.{item.name}")
    return names


def function_args(source, name):
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == name:
            return [arg.arg for arg in node.args.args]
        if isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and f"{node.name}.{item.name}" == name:
                    return [arg.arg for arg in item.args.args]
                if isinstance(item, ast.FunctionDef) and item.name == name:
                    return [arg.arg for arg in item.args.args]
    return None


def looks_like_published_solution(source):
    lowered = source.lower()
    if "raise NotImplementedError" in source:
        return False
    return any(marker.lower() in lowered for marker in SOLUTION_MARKERS)


def check_practice_exercise(errors, exercise):
    folder = ROOT / exercise["path"]
    readme_path = folder / "README.md"
    test_path = folder / "test_exercise.py"
    if not folder.is_dir():
        fail(errors, f"{exercise['id']} folder is missing: {exercise['path']}")
        return
    if not readme_path.is_file():
        fail(errors, f"{exercise['id']} is missing README.md")
        return
    if not test_path.is_file():
        fail(errors, f"{exercise['id']} is missing test_exercise.py")
        return
    readme = readme_path.read_text(encoding="utf-8")
    test_source = test_path.read_text(encoding="utf-8")
    try:
        ast.parse(test_source)
    except SyntaxError as error:
        fail(errors, f"{exercise['id']} test_exercise.py has invalid syntax: {error}")
        return
    if f"pytest {exercise['path']}" not in readme:
        fail(errors, f"{exercise['id']} README does not show its pytest path")
    if exercise["activityType"] == "explain":
        if not (folder / "quiz.json").is_file():
            fail(errors, f"{exercise['id']} is missing quiz.json")
        if not (folder / "answers.json").is_file():
            fail(errors, f"{exercise['id']} is missing answers.json")
        if (folder / "answer.md").is_file():
            fail(errors, f"{exercise['id']} still has the retired answer.md file")
        if "answers.json" not in readme:
            fail(errors, f"{exercise['id']} README does not tell the student to use answers.json")
        if "scripts/run_quiz.py" not in readme:
            fail(errors, f"{exercise['id']} README does not tell the student to start the quiz")
        exercise_path = folder / "exercise.py"
        if exercise_path.is_file():
            source = exercise_path.read_text(encoding="utf-8")
            try:
                ast.parse(source)
            except SyntaxError as error:
                fail(errors, f"{exercise['id']} exercise.py has invalid syntax: {error}")
        return
    exercise_path = folder / "exercise.py"
    if not exercise_path.is_file():
        fail(errors, f"{exercise['id']} is missing exercise.py")
        return
    source = exercise_path.read_text(encoding="utf-8")
    try:
        ast.parse(source)
    except SyntaxError as error:
        fail(errors, f"{exercise['id']} exercise.py has invalid syntax: {error}")
        return
    starter_id = re.search(r"^# Exercise: (\S+)", source, re.M)
    if starter_id and starter_id.group(1) != exercise["id"]:
        fail(
            errors,
            f"{exercise['id']} starter names {starter_id.group(1)} instead of {exercise['id']}",
        )
    if looks_like_published_solution(source):
        fail(errors, f"{exercise['id']} starter looks like a published solution")
    starter_names = defined_functions(source)
    called = set(re.findall(r'expect_return(?:_unchanged)?\([^,]+,\s*[\'"]([A-Za-z_][A-Za-z0-9_]*)[\'"]', test_source))
    missing = sorted(called - starter_names)
    if missing:
        fail(errors, f"{exercise['id']} tests call {missing} but the starter does not define them")
    if exercise.get("resultStyle") == "print" and "expect_return(" in test_source:
        fail(errors, f"{exercise['id']} is a print exercise but the test checks a returned value")
    if exercise.get("resultStyle") == "return" and "expect_return" not in test_source:
        fail(errors, f"{exercise['id']} is a return exercise but the test does not check a returned value")


def exam_dirs():
    exams = ROOT / "exams"
    if not exams.is_dir():
        return []
    return sorted(path for path in exams.iterdir() if (path / "exam.json").is_file())


def check_exam(errors, exam_dir):
    exam = load_json(exam_dir / "exam.json")
    exam_id = exam.get("id")
    if exam_id != exam_dir.name:
        fail(errors, f"{exam_dir.name} exam.json id is {exam_id}")
    if exam.get("totalPoints") != 100:
        fail(errors, f"{exam_id} totalPoints must be 100")
    selection = exam.get("selection") or {}
    part_total = sum((selection.get(key) or {}).get("partPoints", 0) for key in ("partA", "partB", "partC"))
    if part_total != 100:
        fail(errors, f"{exam_id} selection part totals must add to 100")
    readme = (exam_dir / "README.md").read_text(encoding="utf-8") if (exam_dir / "README.md").is_file() else ""
    hebrew = (exam_dir / "README.he.md").read_text(encoding="utf-8") if (exam_dir / "README.he.md").is_file() else ""
    for question in exam.get("questions") or []:
        folder = exam_dir / question["path"]
        qid = question["id"]
        if not folder.is_dir():
            fail(errors, f"{exam_id} {qid} folder is missing")
            continue
        for name in ("README.md", "README.he.md", "exercise.py", "test_exercise.py"):
            if not (folder / name).is_file():
                fail(errors, f"{exam_id} {qid} is missing {name}")
        readme_q = (folder / "README.md").read_text(encoding="utf-8") if (folder / "README.md").is_file() else ""
        hebrew_q = (folder / "README.he.md").read_text(encoding="utf-8") if (folder / "README.he.md").is_file() else ""
        title = question.get("title") or ""
        if title and title not in readme:
            fail(errors, f"{exam_id} README does not list question title {title}")
        if title and title not in readme_q:
            fail(errors, f"{exam_id} {qid} README title does not match exam.json")
        source = (folder / "exercise.py").read_text(encoding="utf-8") if (folder / "exercise.py").is_file() else ""
        test_source = (folder / "test_exercise.py").read_text(encoding="utf-8") if (folder / "test_exercise.py").is_file() else ""
        if source:
            try:
                starter_names = defined_functions(source)
            except SyntaxError as error:
                fail(errors, f"{exam_id} {qid} exercise.py has invalid syntax: {error}")
                starter_names = set()
            if looks_like_published_solution(source):
                fail(errors, f"{exam_id} {qid} starter looks like a published solution")
        else:
            starter_names = set()
        if test_source:
            try:
                ast.parse(test_source)
            except SyntaxError as error:
                fail(errors, f"{exam_id} {qid} test_exercise.py has invalid syntax: {error}")
        subtotal = sum(part.get("points", 0) for part in question.get("subparts") or [])
        if subtotal != question.get("points"):
            fail(errors, f"{exam_id} {qid} subpart points do not add to the question points")
        mapped_tests = []
        for part in question.get("subparts") or []:
            tests = part.get("tests") or []
            if not tests:
                fail(errors, f"{exam_id} {qid} subpart {part.get('id')} has no grading tests")
            mapped_tests.extend(tests)
        for test_name in mapped_tests:
            if test_source and f"def {test_name}(" not in test_source:
                fail(errors, f"{exam_id} {qid} maps missing test {test_name}")
        if (folder / "quiz.json").is_file() or (folder / "answers.json").is_file():
            if not (folder / "quiz.json").is_file():
                fail(errors, f"{exam_id} {qid} is missing quiz.json")
            answers = folder / "answers.json"
            if not answers.is_file():
                fail(errors, f"{exam_id} {qid} is missing answers.json")
            elif "null" not in answers.read_text(encoding="utf-8"):
                fail(errors, f"{exam_id} {qid} answers.json is missing the unanswered placeholders")
            if (folder / "answer.md").is_file():
                fail(errors, f"{exam_id} {qid} must not keep the retired answer.md file")
            if "answers.json" not in readme_q:
                fail(errors, f"{exam_id} {qid} README does not tell the student to use answers.json")
            if "scripts/run_quiz.py" not in readme_q:
                fail(errors, f"{exam_id} {qid} README does not tell the student to start the quiz")
            if hebrew_q and "answers.json" not in hebrew_q:
                fail(errors, f"{exam_id} {qid} Hebrew README does not tell the student to use answers.json")
            if hebrew_q and "scripts/run_quiz.py" not in hebrew_q:
                fail(errors, f"{exam_id} {qid} Hebrew README does not tell the student to start the quiz")
        for required in question.get("required") or []:
            token = required.split("(")[0]
            simple = token.split(".")[-1]
            if source and simple not in starter_names and token not in starter_names:
                fail(errors, f"{exam_id} {qid} starter is missing required name {required}")
            if simple not in {"main", "__init__"} and simple not in readme_q:
                fail(errors, f"{exam_id} {qid} README does not name required {simple}")
            if simple not in {"main", "__init__"} and hebrew_q and simple not in hebrew_q:
                fail(errors, f"{exam_id} {qid} Hebrew README does not name required {simple}")
        for signature in question.get("signatures") or []:
            name = signature.split("(")[0]
            simple = name.split(".")[-1]
            if "(" not in signature or not signature.endswith(")"):
                fail(errors, f"{exam_id} {qid} signature is not readable: {signature}")
                continue
            params = [item.strip() for item in signature[signature.find("(") + 1 : -1].split(",") if item.strip()]
            args = function_args(source, name) if source else None
            if args is None and source:
                args = function_args(source, simple)
            if args is not None and args != params:
                fail(
                    errors,
                    f"{exam_id} {qid} starter signature {simple}{tuple(args)} does not match metadata {signature}",
                )
        report_md = f"reports/{exam_id}-report.md"
        report_json = f"reports/{exam_id}-report.json"
        exam_readme = (exam_dir / "README.md").read_text(encoding="utf-8")
        if report_md not in exam_readme or report_json not in exam_readme:
            fail(errors, f"{exam_id} README does not name {report_md} and {report_json}")
        if hebrew and title:
            # Hebrew exam index should mention the question number at least.
            if f"q{question['number']:02d}" not in hebrew and question.get("titleHe"):
                pass
        old_names = ("digit_span", "count_same_span", "edge_sum", "count_edge")
        if qid == "q02":
            for old in old_names:
                if old in readme_q or old in hebrew_q or old in source or old in test_source:
                    fail(errors, f"{exam_id} q02 still uses outdated name {old}")


def check_planned_subjects(errors, metadata):
    for subject in metadata["subjects"]:
        if subject.get("status") != "planned":
            continue
        if subject.get("exercises"):
            fail(errors, f"{subject['id']} is planned and already lists exercises")
        folder = ROOT / subject["path"]
        exercises_dir = folder / "exercises"
        if exercises_dir.is_dir() and any(exercises_dir.iterdir()):
            fail(errors, f"{subject['id']} is planned but {exercises_dir.relative_to(ROOT)} is not empty")


def main():
    errors = []
    metadata = load_json(ROOT / "curriculum/metadata/curriculum.json")
    check_markdown_links(errors)
    check_beginner_commands(errors)
    check_planned_subjects(errors, metadata)
    exercises = published_exercises(metadata)
    if not exercises:
        fail(errors, "no published exercises were found")
    for exercise in exercises:
        check_practice_exercise(errors, exercise)
    for exam_dir in exam_dirs():
        check_exam(errors, exam_dir)
    checklist = ROOT / "docs/student-readiness-checklist.md"
    if not checklist.is_file():
        fail(errors, "docs/student-readiness-checklist.md is missing")
    if errors:
        print(f"{len(errors)} student-readiness check(s) failed")
        return 1
    print(f"Student-readiness validation passed ({len(exercises)} published exercises)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
