"""Run one exercise and record the names stored in main.

Students print the result. This file is the check, not the student program.

The tracer watches one function: the object stored under the name main
after the file is loaded. A nested function that is also named main is
a different function, so its names are ignored.

The tracer reads that frame's local names on each line and on return.
It does not call locals(). Students do not call locals() either.
"""

import json
import sys
from pathlib import Path


def pack(value):
    """Store a simple object as a type name and a value."""
    if isinstance(value, bool):
        return ["bool", value]
    if isinstance(value, int):
        return ["int", value]
    if isinstance(value, float):
        return ["float", value]
    if isinstance(value, str):
        return ["str", value]
    if value is None:
        return ["NoneType", None]
    return ["other", type(value).__name__]


def snapshot(local_names):
    """Copy the frame's local names. This does not call locals()."""
    packed = {}
    for key, value in local_names.items():
        if key.startswith("__"):
            continue
        packed[key] = pack(value)
    return packed


def _remember(steps, previous, local_names):
    current = snapshot(local_names)
    for key, packed in current.items():
        if previous.get(key) != packed:
            steps.append([key, packed[0], packed[1]])
    previous.clear()
    previous.update(current)


def _tracer(student_code, steps, previous):
    def tracer(frame, event, arg):
        if frame.f_code is not student_code:
            return tracer
        if event in ("line", "return"):
            _remember(steps, previous, frame.f_locals)
        return tracer

    return tracer


def _callable_code(student_main):
    code = getattr(student_main, "__code__", None)
    if code is None or not callable(student_main):
        return None
    return code


def main():
    exercise = Path(sys.argv[1])
    report_path = Path(sys.argv[2])
    steps = []
    previous = {}
    error = None

    try:
        source = exercise.read_text(encoding="utf-8")
        code = compile(source, str(exercise), "exec")
        namespace = {"__name__": "student_exercise", "__file__": str(exercise)}
        exec(code, namespace)
        student_main = namespace.get("main")
        student_code = _callable_code(student_main)
        if student_code is None:
            error = "Define main()."
        else:
            sys.settrace(_tracer(student_code, steps, previous))
            try:
                student_main()
            finally:
                sys.settrace(None)
    except NotImplementedError:
        error = "not_finished"
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
    finally:
        sys.settrace(None)

    report_path.write_text(
        json.dumps({"error": error, "steps": steps}),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
