"""Run one practice program and compare what it prints."""

import io
import subprocess
import sys
from pathlib import Path

EXPLANATION_PLACEHOLDER = "Write your explanation here."


def run_program(exercise_dir, stdin_text, timeout=2):
    """Run exercise.py in a separate process. Return the printed text.

    The time limit stops a loop that never ends.
    """
    exercise_path = Path(exercise_dir) / "exercise.py"
    try:
        result = subprocess.run(
            [sys.executable, str(exercise_path)],
            input=stdin_text,
            text=True,
            capture_output=True,
            timeout=timeout,
            cwd=exercise_path.parent,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise AssertionError(
            "The program did not finish. A loop may not be stopping."
        ) from error
    if result.returncode != 0:
        if "NotImplementedError" in result.stderr:
            raise AssertionError(
                "The exercise is not finished. Write your program inside main()."
            )
        detail = result.stderr.strip() or "The program stopped with an error."
        raise AssertionError(detail)
    return result.stdout


def expect_output(exercise_dir, stdin_text, expected):
    """Fail with the input, the expected text, and the printed text."""
    actual = run_program(exercise_dir, stdin_text)
    if actual != expected:
        shown_input = stdin_text if stdin_text else "(no input)\n"
        raise AssertionError(
            "The printed output does not match.\n"
            "--- Input ---\n"
            f"{shown_input}"
            "--- Expected ---\n"
            f"{expected}"
            "--- Got ---\n"
            f"{actual}"
        )


def expect_explanation_started(answer_path):
    """Check that a written answer was started. Do not grade the words."""
    text = Path(answer_path).read_text(encoding="utf-8")
    if "Answer:" not in text:
        raise AssertionError("answer.md must keep the line Answer:.")
    after = text.split("Answer:", 1)[1]
    lines = []
    for line in after.splitlines():
        stripped = line.strip()
        if not stripped or stripped == "Use short sentences.":
            continue
        lines.append(stripped)
    if not lines or EXPLANATION_PLACEHOLDER in "\n".join(lines):
        raise AssertionError(
            "The explanation is not written yet. "
            "Open answer.md and replace 'Write your explanation here.' "
            "Pytest does not grade the words. "
            "It only checks that the placeholder is gone."
        )
