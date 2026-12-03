"""Run one Lesson 01 program and capture what it prints."""

import importlib.util
import io
import sys
from pathlib import Path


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
