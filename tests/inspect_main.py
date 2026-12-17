"""Run one exercise and record the names stored in main.

Students print the result. This check reads the same list that locals()
returns at the end of main, and the order in which those names change.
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
    packed = {}
    for key, value in local_names.items():
        if key.startswith("__"):
            continue
        packed[key] = pack(value)
    return packed


def main():
    exercise = Path(sys.argv[1])
    report_path = Path(sys.argv[2])
    steps = []
    previous = {}
    error = None

    def remember(local_names):
        nonlocal previous
        current = snapshot(local_names)
        for key, packed in current.items():
            if previous.get(key) != packed:
                steps.append([key, packed[0], packed[1]])
        previous = current

    def tracer(frame, event, arg):
        if frame.f_code.co_name != "main":
            return tracer
        if event in ("line", "return"):
            remember(frame.f_locals)
        return tracer

    try:
        source = exercise.read_text(encoding="utf-8")
        code = compile(source, str(exercise), "exec")
        namespace = {"__name__": "student_exercise", "__file__": str(exercise)}
        exec(code, namespace)
        student_main = namespace.get("main")
        if student_main is None:
            error = "Define main()."
        else:
            sys.settrace(tracer)
            try:
                student_main()
            finally:
                sys.settrace(None)
    except NotImplementedError:
        error = "not_finished"
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"

    report_path.write_text(
        json.dumps({"error": error, "steps": steps}),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
