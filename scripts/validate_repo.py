"""Check structure, links, subject metadata, and the Python Basics examples.

GitHub runs this on the student branch while exercises are still unfinished.
It does not grade those exercises. The answers branch skips the starter rule.
"""

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from starter_policy import require_unfinished_starters  # noqa: E402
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
hours 1
minutes 6
seconds 40
32
5.00
tens 4
fives 0
ones 3
"""
SUBJECT_EXAMPLE_OUTPUT = {
    "01-variables/examples.py": "18\n10\n15\n",
    "02-data-types/examples.py": "int\n4\nfloat\n1.5\nstr\nBo\nbool\nFalse\n",
    "03-input-and-output/examples.py": "Hello, Python\nHello, Ada\nred blue\n",
    "04-type-conversion/examples.py": "11\n2.5\n83\n",
    "05-arithmetic/examples.py": "24\n120\n32\n5.00\n14\n20\n",
    "06-integer-division/examples.py": "hours 1\nminutes 6\nseconds 40\ntens 4\nfives 0\nones 3\n8\n3\n",
}
CONTROL_FLOW_EXAMPLE_OUTPUT = {
    "01-comparisons/examples.py": "True\nFalse\nTrue\nFalse\nTrue\nFalse\n",
    "02-conditions/examples.py": "Negative\nPass\n",
    "03-for-loops/examples.py": "1\n2\n3\n3\n2\n1\n",
    "04-while-loops/examples.py": "1\n2\n3\n",
    "05-nested-loops/examples.py": "***\n***\n",
    "06-basic-counters/examples.py": "6\n-1\n",
}
FUNCTIONS_EXAMPLE_OUTPUT = {
    "01-defining-functions/examples.py": "Tea\nCup\nTea\nCup\n",
    "02-parameters-and-return/examples.py": "Start\n5\n0\n",
    "03-recursion/examples.py": "3\n2\n1\nDone\n6\n24\n13\n12\n",
}
DATA_STRUCTURES_EXAMPLE_OUTPUT = {
    "strings/examples.py": "c\n4\ne\ncode\n",
    "lists/examples.py": "5\n3\n8\n4\n2\n4\n",
}
RESULT_STYLES = ("print", "return")
ORIGINAL_STUDY_ORDER = [
    "py.l01.e01", "py.l01.p01", "py.l01.e02", "py.l01.e03", "py.l01.p02", "py.l01.w01",
    "py.l01.d01", "py.l01.e04", "py.l01.t01", "py.l01.m01", "py.l01.c01", "py.l01.e05",
    "py.l01.e06", "py.l01.c02", "py.l01.d02", "py.l01.e08", "py.l01.p03", "py.l01.c03",
    "py.l01.t02", "py.l01.p04", "py.l01.e07", "py.l01.d03", "py.l01.e09", "py.l01.p05",
    "py.l01.t03", "py.l01.w02", "py.l01.e10", "py.l01.m02",
]


def fail(message):
    print(f"ERROR: {message}")
    return 1


def check_links():
    errors = 0
    for path in ROOT.rglob("*.md"):
        if ".venv" in path.parts or ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for match in LINK.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                continue
            path_part = target.partition("#")[0]
            if path_part == "":
                continue
            resolved = (path.parent / path_part).resolve()
            if not resolved.exists():
                errors += fail(f"{path.relative_to(ROOT)} links to missing {target}")
    return errors


def load_metadata():
    return json.loads((ROOT / "curriculum/metadata/curriculum.json").read_text(encoding="utf-8"))


def check_graph(metadata):
    errors = 0
    if metadata["difficultyLevels"] != list(DIFFICULTIES):
        errors += fail("difficulty levels must be the five standard levels")
    if "Expert" in metadata["difficultyLevels"]:
        errors += fail("Expert is a track, not a difficulty")
    modules = metadata["modules"]
    subjects = metadata["subjects"]
    module_ids = [item["id"] for item in modules]
    subject_ids = [item["id"] for item in subjects]
    if len(module_ids) != len(set(module_ids)):
        errors += fail("duplicate module id")
    if len(subject_ids) != len(set(subject_ids)):
        errors += fail("duplicate subject id")
    if len(modules) != 14:
        errors += fail("expected 14 modules")
    by_id = {item["id"]: item for item in subjects}
    module_set = set(module_ids)
    for subject in subjects:
        if subject["moduleId"] not in module_set:
            errors += fail(f"{subject['id']} names unknown module {subject['moduleId']}")
        for prereq in subject["prerequisites"]:
            if prereq not in by_id:
                errors += fail(f"{subject['id']} prerequisite {prereq} does not exist")
        if subject["status"] == "planned" and subject["exercises"]:
            errors += fail(f"{subject['id']} is planned and already has exercises")
        if subject["status"] == "planned":
            continue
        if not (ROOT / subject["path"] / "README.md").is_file():
            errors += fail(f"{subject['id']} is missing a README")
        if subject["status"] == "implemented":
            required = ["examples.py"]
            if subject["id"] == "py.m14.recursion":
                required.extend(
                    (
                        "materials/classroom.md",
                        "instructor/presentation-outline.md",
                        "instructor/notebooklm-source.md",
                    )
                )
            else:
                required.extend(("presentation-outline.md", "notebooklm-source.md", "classroom.md"))
            for name in required:
                if not (ROOT / subject["path"] / name).is_file():
                    errors += fail(f"{subject['id']} is missing {name}")
    lists = by_id["py.m04.lists"]
    if "py.m05.counting-algorithms" in lists["prerequisites"]:
        errors += fail("lists depend on advanced counting algorithms")
    if "py.m02.basic-counters" not in lists["prerequisites"]:
        errors += fail("lists must depend on basic counters")
    visiting = set()
    visited = set()

    def walk(subject_id):
        nonlocal errors
        if subject_id in visited:
            return
        if subject_id in visiting:
            errors += fail(f"cycle at {subject_id}")
            return
        visiting.add(subject_id)
        for prereq in by_id[subject_id]["prerequisites"]:
            if prereq in by_id:
                walk(prereq)
        visiting.remove(subject_id)
        visited.add(subject_id)

    for subject_id in by_id:
        walk(subject_id)
    listed = set()
    for path_id, path in metadata["paths"].items():
        required = path["required"]
        optional = path["optional"]
        if len(required) != len(set(required)):
            errors += fail(f"duplicate required subject in {path_id}")
        overlap = set(required) & set(optional)
        if overlap:
            errors += fail(f"{path_id} repeats {sorted(overlap)}")
        position = {subject_id: index for index, subject_id in enumerate(required)}
        for subject_id in required + optional:
            if subject_id not in by_id:
                errors += fail(f"{path_id} names unknown subject {subject_id}")
        for subject_id in required:
            for prereq in by_id[subject_id]["prerequisites"]:
                if prereq not in position:
                    errors += fail(
                        f"{path_id} required {subject_id} depends on {prereq}, which is not required earlier"
                    )
                elif position[prereq] > position[subject_id]:
                    errors += fail(f"{path_id} lists {prereq} after {subject_id}")
            for prereq in by_id[subject_id]["prerequisites"]:
                if prereq in optional:
                    errors += fail(f"{path_id} required {subject_id} depends on optional {prereq}")
        for subject_id in optional:
            for prereq in by_id[subject_id]["prerequisites"]:
                if prereq not in position:
                    errors += fail(f"optional {subject_id} on {path_id} depends on {prereq}")
        listed.update(required)
        listed.update(optional)
        page = ROOT / "paths" / path_id / "README.md"
        if not page.is_file():
            errors += fail(f"missing path page {path_id}")
        else:
            text = page.read_text(encoding="utf-8")
            for subject_id in required + optional:
                if subject_id not in text and by_id[subject_id]["title"] not in text:
                    errors += fail(f"{path_id} page omits {subject_id}")
    missing = set(by_id) - listed
    if missing:
        errors += fail(f"subjects missing from every path: {sorted(missing)}")
    for subject_id in ("py.m04.strings", "py.m04.lists"):
        for path_id in ("algorithmic-exam", "professional-python"):
            if subject_id not in metadata["paths"][path_id]["required"]:
                errors += fail(f"{subject_id} must be required on {path_id}")
    for subject_id in ("py.m04.tuples", "py.m04.dictionaries", "py.m04.sets"):
        if subject_id not in metadata["paths"]["professional-python"]["required"]:
            errors += fail(f"{subject_id} must be required on the professional path")
        if subject_id not in metadata["paths"]["algorithmic-exam"]["optional"]:
            errors += fail(f"{subject_id} must stay optional on the exam path")
    if "py.m04.dictionaries" not in metadata["paths"]["expert-algorithms"]["required"]:
        errors += fail("graphs require dictionaries on the expert track")
    return errors


def all_published_exercises(metadata):
    exercises = []
    for subject in metadata["subjects"]:
        exercises.extend(subject["exercises"])
    exercises.extend(metadata["challenges"])
    return exercises


def check_published_exercises(metadata):
    errors = 0
    exercises = all_published_exercises(metadata)
    study_order = metadata["studyOrders"]["py.m01"]
    if len(study_order) != len(set(study_order)):
        errors += fail("Python Basics study order has a duplicate id")
    position = 0
    for exercise_id in study_order:
        if position < len(ORIGINAL_STUDY_ORDER) and exercise_id == ORIGINAL_STUDY_ORDER[position]:
            position += 1
    if position != len(ORIGINAL_STUDY_ORDER):
        errors += fail("the original 28 Python Basics activities changed their relative order")
    by_id = {item["id"]: item for item in exercises}
    if list(by_id) != [item["id"] for item in exercises]:
        errors += fail("duplicate published exercise id")
    by_module = {}
    for subject in metadata["subjects"]:
        for exercise in subject["exercises"]:
            by_module.setdefault(subject["moduleId"], []).append(exercise)
    for challenge in metadata["challenges"]:
        by_module.setdefault(challenge["moduleId"], []).append(challenge)
    for module_id, module_items in by_module.items():
        if not module_items:
            continue
        order = metadata["studyOrders"].get(module_id)
        if not order:
            errors += fail(f"{module_id} has published exercises but no study order")
            continue
        if len(order) != len(set(order)):
            errors += fail(f"{module_id} study order has a duplicate id")
        module_ids = {item["id"] for item in module_items}
        if set(order) != module_ids:
            errors += fail(f"{module_id} exercise ids do not match its study order")
    if set(study_order) != {item["id"] for item in by_module.get("py.m01", [])}:
        errors += fail("Python Basics exercise ids do not match the study order")
    counts = {name: 0 for name in DIFFICULTIES}
    activity_counts = {name: 0 for name in ACTIVITIES}
    expect_starters = require_unfinished_starters()
    for exercise in exercises:
        if exercise["difficulty"] not in DIFFICULTIES:
            errors += fail(f"{exercise['id']} has unknown difficulty {exercise['difficulty']}")
        if exercise["activityType"] not in ACTIVITIES:
            errors += fail(f"{exercise['id']} has unknown activity {exercise['activityType']}")
        if exercise["examReadiness"] not in EXAM_READINESS:
            errors += fail(f"{exercise['id']} has unknown exam readiness")
        if exercise["sourceId"] is not None and not isinstance(exercise["sourceId"], str):
            errors += fail(f"{exercise['id']} has an invalid source id")
        if exercise["resultStyle"] not in RESULT_STYLES:
            errors += fail(f"{exercise['id']} has unknown result style {exercise['resultStyle']}")
        prints_only = exercise["id"].startswith(("py.l01", "py.m01", "py.m02", "py.m03.def"))
        if prints_only and exercise["resultStyle"] != "print":
            errors += fail(f"{exercise['id']} must print")
        if exercise["id"].startswith("py.l01"):
            if exercise["legacyLessonId"] != "py.l01":
                errors += fail(f"{exercise['id']} lost its legacy lesson id")
        elif exercise["legacyLessonId"] is not None:
            errors += fail(f"{exercise['id']} must not claim a legacy lesson id")
        counts[exercise["difficulty"]] = counts.get(exercise["difficulty"], 0) + 1
        activity_counts[exercise["activityType"]] += 1
        folder = ROOT / exercise["path"]
        readme_path = folder / "README.md"
        test_path = folder / "test_exercise.py"
        if not readme_path.is_file() or not test_path.is_file():
            errors += fail(f"{exercise['id']} is missing its README or test")
            continue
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
        if f"pytest {exercise['path']}" not in readme:
            errors += fail(f"{exercise['id']} README does not show its pytest path")
        if exercise["activityType"] == "explain":
            quiz = folder / "quiz.json"
            answers = folder / "answers.json"
            if not quiz.is_file():
                errors += fail(f"{exercise['id']} is missing quiz.json")
            if not answers.is_file():
                errors += fail(f"{exercise['id']} is missing answers.json")
            elif expect_starters and "null" not in answers.read_text(encoding="utf-8"):
                errors += fail(f"{exercise['id']} answers.json is missing the unanswered placeholders")
            if (folder / "answer.md").is_file():
                errors += fail(f"{exercise['id']} still has the retired answer.md file")
            exercise_file = folder / "exercise.py"
            if exercise_file.is_file():
                source = exercise_file.read_text(encoding="utf-8")
                if expect_starters and "NotImplementedError" not in source:
                    errors += fail(f"{exercise['id']} starter does not raise NotImplementedError")
                compile(ast.parse(source), str(exercise_file), "exec")
        else:
            exercise_file = folder / "exercise.py"
            if not exercise_file.is_file():
                errors += fail(f"{exercise['id']} is missing exercise.py")
            else:
                source = exercise_file.read_text(encoding="utf-8")
                if expect_starters and "NotImplementedError" not in source:
                    errors += fail(f"{exercise['id']} starter does not raise NotImplementedError")
                compile(ast.parse(source), str(exercise_file), "exec")
        if exercise["activityType"] == "debug":
            buggy = folder / "buggy.py"
            if not buggy.is_file():
                errors += fail(f"{exercise['id']} is missing buggy.py")
            else:
                compile(ast.parse(buggy.read_text(encoding="utf-8")), str(buggy), "exec")
    original_write_code = [
        exercise for exercise in exercises
        if exercise["id"].startswith("py.l01") and exercise["activityType"] == "write-code"
    ]
    if len(original_write_code) != 10:
        errors += fail("Python Basics must keep the original 10 write-code exercises")
    for name in ACTIVITIES:
        if activity_counts[name] < 1:
            errors += fail(f"Python Basics has no {name} activity")
    for name in DIFFICULTIES:
        if counts[name] < 1:
            errors += fail(f"Python Basics has no {name} exercise")
    data_types = next(item for item in metadata["subjects"] if item["id"] == "py.m01.data-types")
    covered = " ".join(data_types["objectives"]).lower()
    for word in ("integer", "float", "string", "bool"):
        if word not in covered and word not in " ".join(data_types["objectives"]):
            errors += fail(f"data types objectives must name {word}")
    if len(data_types["exercises"]) < 4:
        errors += fail("data types needs activities for the four types")
    control_flow = by_module.get("py.m02", [])
    control_activities = {item["activityType"] for item in control_flow}
    control_levels = {item["difficulty"] for item in control_flow}
    for name in ACTIVITIES:
        if name not in control_activities:
            errors += fail(f"Control Flow has no {name} activity")
    for name in DIFFICULTIES:
        if name not in control_levels:
            errors += fail(f"Control Flow has no {name} exercise")
    for subject in metadata["subjects"]:
        if subject["moduleId"] != "py.m02" or subject["status"] != "implemented":
            continue
        if not subject["exercises"]:
            errors += fail(f"{subject['id']} is implemented without exercises")
    return errors


def check_source_map(metadata):
    errors = 0
    source_map = json.loads((ROOT / "curriculum/metadata/source-map.json").read_text(encoding="utf-8"))
    exercises = source_map["exercises"]
    if len(exercises) != 90:
        errors += fail("source-map.json must contain 90 exercises")
    ids = [item["id"] for item in exercises]
    if len(ids) != len(set(ids)):
        errors += fail("source-map.json has a duplicate id")
    subject_ids = {item["id"] for item in metadata["subjects"]}
    linked = {}
    for exercise in all_published_exercises(metadata):
        source_id = exercise.get("sourceId")
        if not source_id:
            continue
        if source_id in linked:
            errors += fail(f"{source_id} is linked from more than one exercise")
        linked[source_id] = exercise["id"]
    known_ids = set(ids)
    for source_id in linked:
        if source_id not in known_ids:
            errors += fail(f"{linked[source_id]} names unknown source {source_id}")
    exam_level = 0
    for item in exercises:
        if item["status"] not in ("planned", "implemented"):
            errors += fail(f"{item['id']} has unknown status {item['status']}")
        elif item["status"] == "implemented" and item["id"] not in linked:
            errors += fail(f"{item['id']} is implemented without a published exercise")
        elif item["status"] == "planned" and item["id"] in linked:
            errors += fail(f"{item['id']} is still planned but {linked[item['id']]} uses it")
        if item["subjectId"] not in subject_ids:
            errors += fail(f"{item['id']} points at unknown subject {item['subjectId']}")
        if "legacyLessonId" not in item or "lessonId" not in item:
            errors += fail(f"{item['id']} lost its old lesson id")
        if item["proposedDifficulty"] == "Exam Level":
            exam_level += 1
        if "pdfLevel" not in item:
            errors += fail(f"{item['id']} lost pdfLevel")
    if exam_level != 24:
        errors += fail(f"expected 24 Exam Level source rows, found {exam_level}")
    note = source_map.get("note", "")
    if "not a verified official exam classification" not in note:
        errors += fail("source map note must say Exam Level is not a verified official exam classification")
    return errors


def check_examples():
    errors = 0
    script = ROOT / "practices/01-python-basics/examples.py"
    result = subprocess.run([sys.executable, str(script)], check=False, capture_output=True, text=True)
    if result.returncode != 0 or result.stdout != EXAMPLE_OUTPUT:
        errors += fail("shared examples.py output changed")
    base = ROOT / "practices/01-python-basics"
    for relative, expected in SUBJECT_EXAMPLE_OUTPUT.items():
        result = subprocess.run(
            [sys.executable, str(base / relative)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or result.stdout != expected:
            errors += fail(f"{relative} output changed")
    flow = ROOT / "practices/02-control-flow"
    for relative, expected in CONTROL_FLOW_EXAMPLE_OUTPUT.items():
        result = subprocess.run(
            [sys.executable, str(flow / relative)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or result.stdout != expected:
            errors += fail(f"control flow {relative} output changed")
    functions = ROOT / "practices/03-functions"
    for relative, expected in FUNCTIONS_EXAMPLE_OUTPUT.items():
        result = subprocess.run(
            [sys.executable, str(functions / relative)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or result.stdout != expected:
            errors += fail(f"functions {relative} output changed")
    structures = ROOT / "practices/04-data-structures"
    for relative, expected in DATA_STRUCTURES_EXAMPLE_OUTPUT.items():
        result = subprocess.run(
            [sys.executable, str(structures / relative)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0 or result.stdout != expected:
            errors += fail(f"data structures {relative} output changed")
    return errors


def check_compat():
    errors = 0
    required = [
        ROOT / "practices/lesson-01/README.md",
        ROOT / "curriculum/modules/py.l01-variables-io/README.md",
        ROOT / "materials/lesson-01/README.md",
        ROOT / "labs/lesson-01/lesson-01-variables-input-output.ipynb",
        ROOT / "practices/01-python-basics/notebook.ipynb",
    ]
    for path in required:
        if not path.is_file():
            errors += fail(f"missing compatibility file {path.relative_to(ROOT)}")
    pointer = ROOT / "practices/lesson-01/README.md"
    if pointer.is_file():
        text = pointer.read_text(encoding="utf-8")
        if "does not update itself" not in text:
            errors += fail("old practice page must say forks and Classroom assignments do not update themselves")
        if "01-print-a-message" not in text:
            errors += fail("old practice page must map the exercise folders")
    notebook = json.loads((ROOT / "labs/lesson-01/lesson-01-variables-input-output.ipynb").read_text(encoding="utf-8"))
    for cell in notebook["cells"]:
        if cell.get("metadata", {}).get("role") == "demo":
            errors += fail("the compatibility notebook must not run demonstration cells")
    stub_text = json.dumps(notebook)
    if "practices/01-python-basics/notebook.ipynb" not in stub_text:
        errors += fail("the compatibility notebook must link to the new notebook")
    if "pending" in stub_text.lower():
        errors += fail("the compatibility notebook still says the published Colab link is pending")
    if "pointer" not in stub_text.lower():
        errors += fail("the compatibility notebook must say it is a pointer")
    labs = (ROOT / "labs/README.md").read_text(encoding="utf-8")
    if "pending" in labs.lower():
        errors += fail("labs page still says the published Colab link is pending")
    if "practices/01-python-basics/notebook.ipynb" not in labs:
        errors += fail("labs page must link to the Python Basics notebook")
    if (ROOT / "solutions").exists():
        errors += fail("a solutions directory is present")
    generator = ROOT / "scripts/build_lesson01_exercises.py"
    generator_text = generator.read_text(encoding="utf-8")
    if "RETIRED" not in generator_text or "write_text" in generator_text:
        errors += fail("the Lesson 01 generator is not retired")
    retired = subprocess.run([sys.executable, str(generator)], check=False, capture_output=True, text=True)
    if retired.returncode == 0 or "RETIRED" not in retired.stdout:
        errors += fail("the retired generator must exit without writing")
    pytest_ini = (ROOT / "pytest.ini").read_text(encoding="utf-8")
    if "--import-mode=importlib" not in pytest_ini or "practices" not in pytest_ini:
        errors += fail("pytest.ini must collect practices with importlib")
    exams_root = ROOT / "exams"
    if exams_root.is_dir():
        for exam_dir in sorted(exams_root.iterdir()):
            exam_validator = exam_dir / "scripts" / "validate_exam.py"
            if not exam_validator.is_file():
                continue
            result = subprocess.run(
                [sys.executable, str(exam_validator)],
                check=False,
                capture_output=True,
                text=True,
            )
            if result.returncode != 0:
                errors += fail(f"{exam_dir.name} validation failed")
                if result.stdout:
                    print(result.stdout, end="")
                if result.stderr:
                    print(result.stderr, end="")
    return errors


def main():
    metadata = load_metadata()
    errors = (
        check_links()
        + check_graph(metadata)
        + check_published_exercises(metadata)
        + check_source_map(metadata)
        + check_examples()
        + check_compat()
    )
    if errors:
        print(f"{errors} check(s) failed")
        return 1
    print("Repository validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
