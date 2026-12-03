"""Check structure, links, Lesson 01 metadata, and the working examples.

GitHub runs this while student exercises are still unfinished.
It does not grade those exercises.
"""

import ast
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
DIFFICULTIES = ("Beginner", "Easy", "Intermediate", "Exam Level", "Challenge")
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
    if len(exercises) != 10:
        errors += fail("Lesson 01 must list 10 exercises")
    counts = {name: 0 for name in DIFFICULTIES}
    ids = set()
    for exercise in exercises:
        if exercise["id"] in ids:
            errors += fail(f"Duplicate id {exercise['id']}")
        ids.add(exercise["id"])
        counts[exercise["difficulty"]] = counts.get(exercise["difficulty"], 0) + 1
        folder = ROOT / exercise["path"]
        for name in ("README.md", "exercise.py", "test_exercise.py"):
            if not (folder / name).is_file():
                errors += fail(f"Missing {folder.relative_to(ROOT) / name}")
        readme = (folder / "README.md").read_text(encoding="utf-8")
        for heading in ("## Task", "## Input", "## Output", "## Examples", "## Edge cases"):
            if heading not in readme:
                errors += fail(f"{exercise['id']} README is missing {heading}")
        if exercise["id"] not in readme:
            errors += fail(f"{exercise['id']} is missing from its README")
        if os.environ.get("CHECK_STARTERS") == "1":
            source = (folder / "exercise.py").read_text(encoding="utf-8")
            tree = ast.parse(source)
            if "NotImplementedError" not in source:
                errors += fail(f"{exercise['id']} starter does not raise NotImplementedError")
            compile(tree, str(folder / "exercise.py"), "exec")
    for name in DIFFICULTIES:
        if counts.get(name) != 2:
            errors += fail(f"Lesson 01 has {counts.get(name, 0)} {name} exercises, expected 2")
    source_map = json.loads((ROOT / "curriculum/metadata/source-map.json").read_text())
    if len(source_map["exercises"]) != 90:
        errors += fail("source-map.json must contain 90 exercises")
    source_ids = [item["id"] for item in source_map["exercises"]]
    if len(source_ids) != len(set(source_ids)):
        errors += fail("source-map.json has a duplicate id")
    implemented = [item for item in source_map["exercises"] if item["status"] == "implemented"]
    if implemented:
        errors += fail("No PDF source exercise is implemented in this stage")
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
