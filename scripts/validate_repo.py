"""Check structure, links, Lesson 01 metadata, and the working examples.

GitHub runs this while student exercises are still unfinished.
It does not grade those exercises.
"""

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
DIFFICULTIES = ("Beginner", "Easy", "Intermediate", "Advanced", "Challenge")
ACTIVITIES = (
    "write-code",
    "predict-output",
    "trace-table",
    "debug",
    "complete-code",
    "explain",
    "combined",
)
EXAM_READINESS = ("intro-practice", "lesson-check")
EXAMPLE_OUTPUT = """Hello, Python
Hello, Ada
11
18
24
120
1 6 40
32
5.00
4
0
3
"""


def fail(message):
    print(f"ERROR: {message}")
    return 1


def check_links():
    errors = 0
    for path in ROOT.rglob("*.md"):
        if ".venv" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                continue
            path_part, _, _fragment = target.partition("#")
            if path_part == "":
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                errors += fail(f"{path.relative_to(ROOT)} links to missing {target}")
    return errors


def check_lesson_01():
    errors = 0
    metadata = json.loads((ROOT / "curriculum/metadata/curriculum.json").read_text())
    lesson = next(item for item in metadata["lessons"] if item["id"] == "py.l01")
    exercises = lesson["exercises"]
    if len(exercises) < 10:
        errors += fail("Lesson 01 must list the 10 coding exercises plus the other activities")
    counts = {name: 0 for name in DIFFICULTIES}
    activity_counts = {name: 0 for name in ACTIVITIES}
    ids = set()
    paths = set()
    for exercise in exercises:
        if exercise["id"] in ids:
            errors += fail(f"Duplicate id {exercise['id']}")
        ids.add(exercise["id"])
        if exercise["path"] in paths:
            errors += fail(f"Duplicate path {exercise['path']}")
        paths.add(exercise["path"])
        if exercise["difficulty"] not in DIFFICULTIES:
            errors += fail(f"{exercise['id']} has unknown difficulty {exercise['difficulty']}")
        if exercise["activityType"] not in ACTIVITIES:
            errors += fail(f"{exercise['id']} has unknown activity {exercise['activityType']}")
        if exercise["examReadiness"] not in EXAM_READINESS:
            errors += fail(f"{exercise['id']} has unknown exam readiness")
        if exercise["examReadiness"] == "official-exam":
            errors += fail(f"{exercise['id']} is marked as an official exam")
        if exercise["sourceId"] is not None:
            errors += fail(f"{exercise['id']} must not implement a PDF source id yet")
        counts[exercise["difficulty"]] = counts.get(exercise["difficulty"], 0) + 1
        activity_counts[exercise["activityType"]] = (
            activity_counts.get(exercise["activityType"], 0) + 1
        )
        folder = ROOT / exercise["path"]
        readme_path = folder / "README.md"
        test_path = folder / "test_exercise.py"
        if not readme_path.is_file():
            errors += fail(f"Missing {readme_path.relative_to(ROOT)}")
            continue
        if not test_path.is_file():
            errors += fail(f"Missing {test_path.relative_to(ROOT)}")
        readme = readme_path.read_text(encoding="utf-8")
        for heading in ("## Task", "## Input", "## Output", "## Examples", "## Edge cases", "## Steps"):
            if heading not in readme:
                errors += fail(f"{exercise['id']} README is missing {heading}")
        if "Trace the algorithm by hand." not in readme:
            errors += fail(f"{exercise['id']} README is missing the hand trace step")
        if exercise["id"] not in readme:
            errors += fail(f"{exercise['id']} is missing from its README")
        if "Exam Level" in readme:
            errors += fail(f"{exercise['id']} still says Exam Level")
        if exercise["activityType"] == "explain":
            answer = folder / "answer.md"
            if not answer.is_file():
                errors += fail(f"{exercise['id']} is missing answer.md")
            elif "Write your explanation here." not in answer.read_text(encoding="utf-8"):
                errors += fail(f"{exercise['id']} answer.md is missing the placeholder")
        else:
            exercise_file = folder / "exercise.py"
            if not exercise_file.is_file():
                errors += fail(f"Missing {exercise_file.relative_to(ROOT)}")
            else:
                source = exercise_file.read_text(encoding="utf-8")
                tree = ast.parse(source)
                if "NotImplementedError" not in source:
                    errors += fail(f"{exercise['id']} starter does not raise NotImplementedError")
                compile(tree, str(exercise_file), "exec")
        if exercise["activityType"] == "debug":
            buggy = folder / "buggy.py"
            if not buggy.is_file():
                errors += fail(f"{exercise['id']} is missing buggy.py")
            else:
                compile(ast.parse(buggy.read_text(encoding="utf-8")), str(buggy), "exec")
    if activity_counts["write-code"] != 10:
        errors += fail("Lesson 01 must keep 10 write-code exercises")
    for name in ACTIVITIES:
        if activity_counts.get(name, 0) < 1:
            errors += fail(f"Lesson 01 has no {name} activity")
    for name in DIFFICULTIES:
        if counts.get(name, 0) < 1:
            errors += fail(f"Lesson 01 has no {name} exercise")
    pytest_ini = (ROOT / "pytest.ini").read_text(encoding="utf-8")
    if "--import-mode=importlib" not in pytest_ini:
        errors += fail("pytest.ini must use importlib so every test_exercise.py can run together")
    source_map = json.loads((ROOT / "curriculum/metadata/source-map.json").read_text())
    if len(source_map["exercises"]) != 90:
        errors += fail("source-map.json must contain 90 exercises")
    source_ids = [item["id"] for item in source_map["exercises"]]
    if len(source_ids) != len(set(source_ids)):
        errors += fail("source-map.json has a duplicate id")
    lesson_ids = {item["id"] for item in metadata["lessons"]}
    for item in source_map["exercises"]:
        if item["lessonId"] not in lesson_ids:
            errors += fail(f"{item['id']} points at unknown lesson {item['lessonId']}")
        if item["status"] != "planned":
            errors += fail(f"{item['id']} is marked {item['status']}. No PDF exercise is implemented yet")
    return errors


def check_examples():
    script = ROOT / "curriculum/modules/py.l01-variables-io/examples.py"
    result = subprocess.run(
        [sys.executable, str(script)],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(result.stderr)
        return fail("examples.py failed")
    if result.stdout != EXAMPLE_OUTPUT:
        print("Expected:")
        print(EXAMPLE_OUTPUT)
        print("Got:")
        print(result.stdout)
        return fail("examples.py output changed")
    return 0


def main():
    errors = check_links() + check_lesson_01() + check_examples()
    if errors:
        print(f"{errors} check(s) failed")
        return 1
    print("Repository validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
