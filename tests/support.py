"""Run one Lesson 01 program and compare what it prints."""

import importlib.util
import io
import sys
from pathlib import Path

EXPLANATION_PLACEHOLDER = "Write your explanation here."


def run_program(exercise_dir, stdin_text):
    """Call main() in exercise.py. Return the printed text."""
    exercise_path = Path(exercise_dir) / "exercise.py"
    module_name = "student_" + exercise_path.parent.name.replace("-", "_")
    spec = importlib.util.spec_from_file_location(module_name, exercise_path)
    module = importlib.util.module_from_spec(spec)
    old_stdin = sys.stdin
    old_stdout = sys.stdout
    sys.stdin = io.StringIO(stdin_text)
    sys.stdout = io.StringIO()
    try:
        spec.loader.exec_module(module)
        try:
            module.main()
        except NotImplementedError as error:
            raise AssertionError(
                "The exercise is not finished. Write your program inside main()."
            ) from error
        return sys.stdout.getvalue()
    finally:
        sys.stdin = old_stdin
        sys.stdout = old_stdout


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
