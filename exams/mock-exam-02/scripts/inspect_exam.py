"""Run one exam command against student code and write a JSON report.

Students do not run this file. The parent process applies the time limit.
The student environment does not receive course credentials or a GitHub token.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path


def pack(value):
    """Store a returned value, including lists and nested lists."""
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
        return ["list", [pack(item) for item in value]]
    if isinstance(value, tuple):
        return ["tuple", [pack(item) for item in value]]
    if hasattr(value, "__dict__"):
        public = {
            key: pack(item)
            for key, item in vars(value).items()
            if not str(key).startswith("_")
        }
        return ["object", [type(value).__name__, public]]
    return ["other", type(value).__name__]


def write_report(report_path, payload):
    report_path.write_text(json.dumps(payload), encoding="utf-8")


def revive(value, namespace):
    """Rebuild lists and simple objects described in the command."""
    if isinstance(value, list):
        return [revive(item, namespace) for item in value]
    if isinstance(value, dict) and value.get("__type__") == "object":
        class_name = value["class"]
        cls = namespace.get(class_name)
        if cls is None:
            raise AttributeError(f"Define {class_name} in exercise.py.")
        attrs = {key: revive(item, namespace) for key, item in value.get("attrs", {}).items()}
        if value.get("construct"):
            args = [revive(item, namespace) for item in value.get("args", [])]
            obj = cls(*args)
        else:
            obj = cls.__new__(cls)
        for key, item in attrs.items():
            setattr(obj, key, item)
        return obj
    return value


def public_attrs(obj, names):
    stored = {}
    for name in names:
        if not hasattr(obj, name):
            stored[name] = ["missing", None]
        else:
            stored[name] = pack(getattr(obj, name))
    return stored


def run_command(namespace, command):
    op = command["op"]
    printed = ""
    if op == "call":
        function = namespace.get(command["name"])
        if not callable(function):
            return {"status": "missing_function", "error": f"Define {command['name']} in exercise.py."}
        args = [revive(item, namespace) for item in command.get("args", [])]
        result = function(*args)
        return {"status": "ok", "result": pack(result), "printed": ""}
    if op == "call_print":
        function = namespace.get(command["name"])
        if not callable(function):
            return {"status": "missing_function", "error": f"Define {command['name']} in exercise.py."}
        args = [revive(item, namespace) for item in command.get("args", [])]
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = function(*args)
        printed = buffer.getvalue()
        return {"status": "ok", "result": pack(result), "printed": printed}
    if op == "call_mutate":
        function = namespace.get(command["name"])
        if not callable(function):
            return {"status": "missing_function", "error": f"Define {command['name']} in exercise.py."}
        args = [revive(item, namespace) for item in command.get("args", [])]
        result = function(*args)
        mutated_index = command.get("mutate", 0)
        return {
            "status": "ok",
            "result": pack(result),
            "mutated": pack(args[mutated_index]),
            "printed": "",
        }
    if op == "construct":
        class_name = command["class"]
        cls = namespace.get(class_name)
        if cls is None:
            return {"status": "missing_function", "error": f"Define {class_name} in exercise.py."}
        args = [revive(item, namespace) for item in command.get("args", [])]
        obj = cls(*args)
        return {
            "status": "ok",
            "attrs": public_attrs(obj, command.get("attrs", [])),
            "printed": "",
        }
    if op == "method":
        class_name = command["class"]
        cls = namespace.get(class_name)
        if cls is None:
            return {"status": "missing_function", "error": f"Define {class_name} in exercise.py."}
        construct_args = [revive(item, namespace) for item in command.get("construct_args", [])]
        obj = cls(*construct_args)
        for key, item in command.get("attrs", {}).items():
            setattr(obj, key, revive(item, namespace))
        method = getattr(obj, command["method"], None)
        if not callable(method):
            return {
                "status": "missing_function",
                "error": f"Define {command['method']} on {class_name}.",
            }
        args = [revive(item, namespace) for item in command.get("args", [])]
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = method(*args)
        payload = {
            "status": "ok",
            "result": pack(result),
            "printed": buffer.getvalue(),
            "attrs": public_attrs(obj, command.get("read_attrs", [])),
        }
        return payload
    if op == "methods":
        class_name = command["class"]
        cls = namespace.get(class_name)
        if cls is None:
            return {"status": "missing_function", "error": f"Define {class_name} in exercise.py."}
        construct_args = [revive(item, namespace) for item in command.get("construct_args", [])]
        obj = cls(*construct_args)
        for key, item in command.get("attrs", {}).items():
            setattr(obj, key, revive(item, namespace))
        results = []
        printed_parts = []
        for call in command.get("calls", []):
            method = getattr(obj, call["method"], None)
            if not callable(method):
                return {
                    "status": "missing_function",
                    "error": f"Define {call['method']} on {class_name}.",
                }
            args = [revive(item, namespace) for item in call.get("args", [])]
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                result = method(*args)
            results.append(pack(result))
            printed_parts.append(buffer.getvalue())
        return {
            "status": "ok",
            "results": results,
            "printed": "".join(printed_parts),
            "attrs": public_attrs(obj, command.get("read_attrs", [])),
        }
    if op == "main":
        main = namespace.get("main")
        if not callable(main):
            return {"status": "missing_function", "error": "Define main in exercise.py."}
        stdin_text = command.get("stdin", "")
        buffer = io.StringIO()
        stdin = io.StringIO(stdin_text)
        with contextlib.redirect_stdout(buffer):
            old_stdin = sys.stdin
            sys.stdin = stdin
            try:
                main()
            finally:
                sys.stdin = old_stdin
        return {"status": "ok", "printed": buffer.getvalue(), "result": pack(None)}
    return {"status": "infrastructure", "error": f"Unknown exam command {op}."}


def main():
    exercise = Path(sys.argv[1])
    report_path = Path(sys.argv[2])
    command = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    payload = {
        "status": "infrastructure",
        "error": "The check did not finish.",
        "result": None,
        "printed": "",
    }
    try:
        source = exercise.read_text(encoding="utf-8")
        code = compile(source, str(exercise), "exec")
        namespace = {"__name__": "student_exercise", "__file__": str(exercise)}
        exec(code, namespace)
        payload = run_command(namespace, command)
        payload.setdefault("error", None)
        payload.setdefault("printed", "")
        payload.setdefault("result", None)
    except NotImplementedError:
        payload = {
            "status": "not_finished",
            "error": "not_finished",
            "result": None,
            "printed": "",
        }
    except Exception as exc:
        payload = {
            "status": "exception",
            "error": f"{type(exc).__name__}: {exc}",
            "result": None,
            "printed": "",
        }
    write_report(report_path, payload)


if __name__ == "__main__":
    main()
