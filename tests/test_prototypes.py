"""Run the three demonstrations. Stand-ins in tests/ are not exercise solutions."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

AGE = "practices/01-python-basics/01-variables/exercises/02-trace-next-year"
CALLS = "practices/03-functions/01-defining-functions/exercises/05-trace-the-calls"
RETURN_DEMO = "curriculum/demonstrations/parameters-and-return"


def _pytest(folder):
    return subprocess.run(
        [sys.executable, "-m", "pytest", folder, "-q", "--tb=short"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_variable_prototype_fails_until_the_starter_is_written():
    result = _pytest(AGE)
    output = result.stdout + result.stderr
    assert result.returncode == 1
    assert "Checked: the printed line, then the names age and next_age in order" in output
    assert "The exercise is not finished" in output
    assert "Hint:" in output
    assert "Review:" in output
    assert "1 failed, 1 passed" in output


def test_function_prototype_fails_until_the_starter_is_written():
    result = _pytest(CALLS)
    output = result.stdout + result.stderr
    assert result.returncode == 1
    assert "Checked: the printed lines A, B, and A, and the name called before each call" in output
    assert "The exercise is not finished" in output
    assert "Hint:" in output
    assert "Review:" in output
    assert "1 failed" in output


def test_return_demonstration_accepts_and_rejects():
    result = _pytest(RETURN_DEMO)
    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    assert "3 passed" in output
