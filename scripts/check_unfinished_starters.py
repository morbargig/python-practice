"""Confirm Python Basics tests run, and unfinished starters fail.

A passing student suite would mean a solution was left in the repository.
This script does not grade a finished student folder.
The answers branch is graded by the exercise-test workflow instead.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from starter_policy import require_unfinished_starters  # noqa: E402
from tests.support import expect_explanation_started, run_program  # noqa: E402


def fail(message):
    print(f"ERROR: {message}")
    return 1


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
            "challenges",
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
    elif "ERROR" in output:
        print(output)
        errors += fail("Python Basics tests have collection errors")
    if errors:
        return 1
    print("Unfinished Python Basics exercises fail as expected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
