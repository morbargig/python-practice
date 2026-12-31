"""Confirm published tests run, and unfinished starters fail.

A passing student suite would mean a solution was left in the repository.
This script does not grade a finished student folder.
The answers branch is graded by the grade-submissions workflow instead.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from starter_policy import require_unfinished_starters  # noqa: E402
from tests.support import expect_explanation_started, run_program  # noqa: E402


def fail(message):
    print(f"ERROR: {message}")
    return 1


def pytest_could_not_collect(output):
    """True for pytest collection failures, not for a failed assertion."""
    if "ERROR collecting" in output:
        return True
    return re.search(r"(?:^|\s)\d+ errors?\b", output) is not None


def main():
    if not require_unfinished_starters():
        print("Answers branch: unfinished-starter check skipped")
        return 0
    errors = 0
    print_exercise = ROOT / "practices/01-python-basics/03-input-and-output/exercises/01-print-a-message"
    explanation = (
        ROOT
        / "practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number/answer.md"
    )
    try:
        run_program(print_exercise, "")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected starter failure: {error}")
    else:
        errors += fail("The print exercise starter did not fail")

    try:
        expect_explanation_started(explanation)
    except AssertionError as error:
        if "not written" not in str(error):
            errors += fail(f"Unexpected explanation failure: {error}")
    else:
        errors += fail("The explanation placeholder did not fail")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "practices/01-python-basics",
            "challenges/27-combined-greeting-and-age",
            "challenges/28-combined-cost-and-change",
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout + result.stderr
    if result.returncode == 0:
        print(output)
        errors += fail("Unfinished Python Basics exercises passed")
    elif result.returncode != 1:
        print(output)
        errors += fail("pytest could not collect the Python Basics tests")
    elif pytest_could_not_collect(output):
        print(output)
        errors += fail("Python Basics tests have collection errors")

    flow_starter = ROOT / "practices/02-control-flow/01-comparisons/exercises/02-check-zero"
    try:
        run_program(flow_starter, "0\n")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected Control Flow starter failure: {error}")
    else:
        errors += fail("The Control Flow starter did not fail")

    with tempfile.TemporaryDirectory() as temp_name:
        temp = Path(temp_name)
        (temp / "exercise.py").write_text(
            "def main():\n"
            "    while True:\n"
            "        pass\n"
            "\n"
            "if __name__ == '__main__':\n"
            "    main()\n",
            encoding="utf-8",
        )
        try:
            run_program(temp, "", timeout=1)
        except AssertionError as error:
            if "did not finish" not in str(error):
                errors += fail(f"Unexpected timeout failure: {error}")
        else:
            errors += fail("An infinite loop was not stopped")

    flow = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "practices/02-control-flow",
            "challenges/29-number-statistics",
            "challenges/30-positive-and-negative-numbers",
            "challenges/31-divisibility-statistics",
            "challenges/32-increasing-input",
            "challenges/33-number-pattern",
            "challenges/34-combined-loop-challenge",
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    flow_output = flow.stdout + flow.stderr
    if flow.returncode == 0:
        print(flow_output)
        errors += fail("Unfinished Control Flow exercises passed")
    elif flow.returncode != 1:
        print(flow_output)
        errors += fail("pytest could not collect the Control Flow tests")
    elif pytest_could_not_collect(flow_output):
        print(flow_output)
        errors += fail("Control Flow tests have collection errors")

    functions_starter = (
        ROOT / "practices/03-functions/defining-functions/exercises/02-print-a-welcome"
    )
    parameters_starter = (
        ROOT / "practices/03-functions/parameters-and-return/exercises/02-return-a-doubled-number"
    )
    try:
        run_program(functions_starter, "")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected Defining Functions starter failure: {error}")
    else:
        errors += fail("The Defining Functions starter did not fail")

    parameters = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(parameters_starter),
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    parameters_output = parameters.stdout + parameters.stderr
    if parameters.returncode == 0:
        print(parameters_output)
        errors += fail("The Parameters and Return starter passed")
    elif parameters.returncode != 1:
        print(parameters_output)
        errors += fail("pytest could not collect the Parameters and Return starter")
    elif pytest_could_not_collect(parameters_output):
        print(parameters_output)
        errors += fail("Parameters and Return starter tests have collection errors")
    elif "not finished" not in parameters_output:
        print(parameters_output)
        errors += fail("The Parameters and Return starter did not fail as unfinished")

    functions = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "practices/03-functions",
            "challenges/35-call-the-right-message",
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    functions_output = functions.stdout + functions.stderr
    if functions.returncode == 0:
        print(functions_output)
        errors += fail("Unfinished Defining Functions exercises passed")
    elif functions.returncode != 1:
        print(functions_output)
        errors += fail("pytest could not collect the Defining Functions tests")
    elif pytest_could_not_collect(functions_output):
        print(functions_output)
        errors += fail("Defining Functions tests have collection errors")
    strings_starter = (
        ROOT / "practices/04-data-structures/strings/exercises/02-print-the-first-character"
    )
    try:
        run_program(strings_starter, "code\n")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected Strings starter failure: {error}")
    else:
        errors += fail("The Strings starter did not fail")

    lists_starter = (
        ROOT / "practices/04-data-structures/lists/exercises/02-print-the-first-element"
    )
    try:
        run_program(lists_starter, "4\n7\n2\n")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected Lists starter failure: {error}")
    else:
        errors += fail("The Lists starter did not fail")

    recursion_starter = (
        ROOT / "practices/14-expert-algorithms/recursion/exercises/01-recursive-countdown"
    )
    recursion = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(recursion_starter),
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    recursion_output = recursion.stdout + recursion.stderr
    if recursion.returncode == 0:
        print(recursion_output)
        errors += fail("The Recursion starter passed")
    elif recursion.returncode != 1:
        print(recursion_output)
        errors += fail("pytest could not collect the Recursion starter")
    elif pytest_could_not_collect(recursion_output):
        print(recursion_output)
        errors += fail("Recursion starter tests have collection errors")
    elif "not finished" not in recursion_output:
        print(recursion_output)
        errors += fail("The Recursion starter did not fail as unfinished")

    recursion_suite = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "practices/14-expert-algorithms/recursion",
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    recursion_suite_output = recursion_suite.stdout + recursion_suite.stderr
    if recursion_suite.returncode == 0:
        print(recursion_suite_output)
        errors += fail("Unfinished Recursion exercises passed")
    elif recursion_suite.returncode != 1:
        print(recursion_suite_output)
        errors += fail("pytest could not collect the Recursion tests")
    elif pytest_could_not_collect(recursion_suite_output):
        print(recursion_suite_output)
        errors += fail("Recursion tests have collection errors")

    strings = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "practices/04-data-structures",
            "-q",
            "--tb=line",
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    strings_output = strings.stdout + strings.stderr
    if strings.returncode == 0:
        print(strings_output)
        errors += fail("Unfinished Data Structures exercises passed")
    elif strings.returncode != 1:
        print(strings_output)
        errors += fail("pytest could not collect the Data Structures tests")
    elif pytest_could_not_collect(strings_output):
        print(strings_output)
        errors += fail("Data Structures tests have collection errors")
    for exam_id, question_id in (
        ("mock-exam-01", "q01"),
        ("mock-exam-02", "q01"),
        ("mock-exam-03", "q01"),
        ("recursion-exam-01", "q03"),
        ("recursion-exam-02", "q05"),
        ("recursion-exam-03", "q04"),
    ):
        exam_question = ROOT / "exams" / exam_id / "questions" / question_id
        if not exam_question.is_dir():
            continue
        exam = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                str(exam_question),
                "-q",
                "--tb=line",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        exam_output = exam.stdout + exam.stderr
        if exam.returncode == 0:
            print(exam_output)
            errors += fail(f"The {exam_id} starter passed")
        elif exam.returncode != 1:
            print(exam_output)
            errors += fail(f"pytest could not collect the {exam_id} starter")
        elif pytest_could_not_collect(exam_output):
            print(exam_output)
            errors += fail(f"{exam_id} starter tests have collection errors")
        elif "not finished" not in exam_output:
            print(exam_output)
            errors += fail(f"The {exam_id} starter did not fail as unfinished")
    if errors:
        return 1
    print("Unfinished starters fail as expected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
