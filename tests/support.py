"""Run one practice program and compare what it prints.

After the data-types lesson, a check can also read the names in main.
That list is what locals() returns. Students still print the result.
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

INSPECTOR = Path(__file__).resolve().parent / "inspect_main.py"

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


def inspect_program(exercise_dir, stdin_text, timeout=2):
    """Run main() and return the printed text and each stored change.

    A change is the name, the type name, and the value, in order.
    """
    exercise_path = Path(exercise_dir) / "exercise.py"
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as handle:
        report_path = Path(handle.name)
    try:
        result = subprocess.run(
            [sys.executable, str(INSPECTOR), str(exercise_path), str(report_path)],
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
    if not report_path.is_file():
        detail = result.stderr.strip() or "The program stopped with an error."
        raise AssertionError(detail)
    report = json.loads(report_path.read_text(encoding="utf-8"))
    report_path.unlink(missing_ok=True)
    error_name = report.get("error")
    if error_name == "not_finished":
        raise AssertionError(
            "The exercise is not finished. Write your program inside main()."
        )
    if error_name:
        raise AssertionError(error_name)
    if result.returncode != 0:
        detail = result.stderr.strip() or "The program stopped with an error."
        raise AssertionError(detail)
    return result.stdout, report["steps"]


def _show_steps(steps):
    if not steps:
        return "(no names were stored)\n"
    lines = []
    for name, type_name, value in steps:
        lines.append(f"{name} = {value!r} ({type_name})")
    return "\n".join(lines) + "\n"


def _pack_expected(value):
    if isinstance(value, bool):
        return ("bool", value)
    if isinstance(value, int):
        return ("int", value)
    if isinstance(value, float):
        return ("float", value)
    if isinstance(value, str):
        return ("str", value)
    if value is None:
        return ("NoneType", None)
    raise AssertionError(f"The check cannot store {type(value).__name__}.")


def expect_program(exercise_dir, stdin_text, printed, steps=None, names=None):
    """Check the printed result and, when asked, the names stored in main.

    steps is the order of changes for the names in that list. Other names
    are allowed. names checks the final value of each listed name.
    """
    actual, recorded = inspect_program(exercise_dir, stdin_text)
    if actual != printed:
        shown_input = stdin_text if stdin_text else "(no input)\n"
        raise AssertionError(
            "The printed output does not match.\n"
            "--- Input ---\n"
            f"{shown_input}"
            "--- Expected ---\n"
            f"{printed}"
            "--- Got ---\n"
            f"{actual}"
        )
    if steps is not None:
        watched = {name for name, _value in steps}
        relevant = [
            [name, type_name, value]
            for name, type_name, value in recorded
            if name in watched
        ]
        expected = [
            [name, *_pack_expected(value)] for name, value in steps
        ]
        if relevant != expected:
            raise AssertionError(
                "The names in main do not follow the steps.\n"
                "--- Expected ---\n"
                f"{_show_steps(expected)}"
                "--- Got ---\n"
                f"{_show_steps(relevant)}"
            )
    if names is not None:
        final = {}
        for name, type_name, value in recorded:
            final[name] = (type_name, value)
        for name, value in names.items():
            type_name, packed = _pack_expected(value)
            got = final.get(name)
            if got != (type_name, packed):
                shown = "missing" if got is None else f"{got[1]!r} ({got[0]})"
                raise AssertionError(
                    f"{name} should be {packed!r} ({type_name}), got {shown}."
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
