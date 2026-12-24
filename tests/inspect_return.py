"""Call one student function and write a structured report.

Students do not run this file. The check loads exercise.py in this
separate process, calls the named function, and writes JSON. It does
not call main().

The parent process applies the time limit. This file only reports what
happened in the student program.
"""

import json
import sys
from pathlib import Path


def pack(value):
    """Store a simple returned value as a type name and a value."""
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
    if isinstance(value, list):
        packed_items = []
        for item in value:
            packed = pack(item)
            if packed[0] == "other":
                return ["other", "list"]
            packed_items.append(packed)
        return ["list", packed_items]
    return ["other", type(value).__name__]


def write_report(report_path, payload):
    report_path.write_text(json.dumps(payload), encoding="utf-8")


def main():
    exercise = Path(sys.argv[1])
    report_path = Path(sys.argv[2])
    function_name = sys.argv[3]
    args = json.loads(sys.argv[4])
    payload = {
        "status": "infrastructure",
        "error": "The check did not finish.",
        "type": None,
        "value": None,
    }

    try:
        source = exercise.read_text(encoding="utf-8")
        code = compile(source, str(exercise), "exec")
        namespace = {"__name__": "student_exercise", "__file__": str(exercise)}
        exec(code, namespace)
        function = namespace.get(function_name)
        if not callable(function):
            payload = {
                "status": "missing_function",
                "error": f"Define {function_name} in exercise.py.",
                "type": None,
                "value": None,
            }
        else:
            result = function(*args)
            packed = pack(result)
            packed_args = []
            args_ok = True
            for item in args:
                packed_item = pack(item)
                if packed_item[0] == "other":
                    args_ok = False
                    break
                packed_args.append(packed_item)
            payload = {
                "status": "ok",
                "error": None,
                "type": packed[0],
                "value": packed[1],
                "args": packed_args if args_ok else None,
            }
    except NotImplementedError:
        payload = {
            "status": "not_finished",
            "error": "not_finished",
            "type": None,
            "value": None,
        }
    except Exception as exc:
        payload = {
            "status": "exception",
            "error": f"{type(exc).__name__}: {exc}",
            "type": None,
            "value": None,
        }

    write_report(report_path, payload)


if __name__ == "__main__":
    main()
