"""Confirm Lesson 01 tests run, and unfinished starters fail.

A passing student suite would mean a solution was left in the repository.
This script does not grade a finished student folder.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tests.support import expect_explanation_started, run_program  # noqa: E402


def fail(message):
    print(f"ERROR: {message}")
    return 1


def main():
    errors = 0
    try:
        run_program(ROOT / "practices/lesson-01/01-print-a-message", "")
    except AssertionError as error:
        if "not finished" not in str(error):
            errors += fail(f"Unexpected starter failure: {error}")
    else:
        errors += fail("The print exercise starter did not fail")

    try:
        expect_explanation_started(
            ROOT / "practices/lesson-01/25-explain-text-and-number/answer.md"
        )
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
            "practices/lesson-01",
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
        errors += fail("Unfinished Lesson 01 exercises passed")
    elif result.returncode != 1:
        print(output)
        errors += fail("pytest could not collect the Lesson 01 tests")
    elif "ERROR" in output:
        print(output)
        errors += fail("Lesson 01 tests have collection errors")
    if errors:
        return 1
    print("Unfinished Lesson 01 exercises fail as expected")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
