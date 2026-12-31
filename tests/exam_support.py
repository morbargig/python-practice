"""Run mock-exam student code in a separate process.

The helpers reuse the practice environment rules: a time limit, a small
environment, and no GitHub token. A timeout is not a sandbox.

These checks compare behavior. They do not grade written explanations.
"""

from __future__ import annotations

import json
import sys
import tempfile
import types
from pathlib import Path

from tests.support import (
    ExerciseNotFinished,
    InfrastructureError,
    MissingExercise,
    MissingFunction,
    OutputMismatch,
    ProgramError,
    ProgramTimeout,
    ReturnedValueMismatch,
    UNFINISHED_FUNCTION,
    _crash_message,
    _fail,
    _run_student,
    expect_quiz,
    expect_quiz_question,
)

INSPECTOR = Path(__file__).resolve().parents[1] / "exams" / "mock-exam-01" / "scripts" / "inspect_exam.py"


def inspector_for(exercise_dir):
    """Use the inspector that belongs to this exam folder.

    Framework tests can still replace INSPECTOR. A missing helper is an
    infrastructure error, not a student status.
    """
    folder = Path(exercise_dir).resolve()
    if folder.parent.name == "questions":
        return folder.parent.parent / "scripts" / "inspect_exam.py"
    return INSPECTOR


def unpack(packed):
    if not isinstance(packed, list) or len(packed) != 2:
        raise InfrastructureError("The exam report stored a value the check cannot read.")
    type_name, value = packed
    if type_name == "NoneType":
        return None
    if type_name in {"bool", "int", "float", "str"}:
        return value
    if type_name in {"list", "tuple"}:
        items = [unpack(item) for item in value]
        return items if type_name == "list" else tuple(items)
    if type_name == "object":
        if not isinstance(value, list) or len(value) != 2:
            raise InfrastructureError("The exam report stored an object the check cannot read.")
        class_name, attrs = value
        unpacked = {key: unpack(item) for key, item in attrs.items()}
        unpacked["__class__"] = class_name
        return unpacked
    return value


def run_exam_command(exercise_dir, command, timeout=2):
    """Run one command against exercise.py. Return the structured report."""
    exercise_path = Path(exercise_dir) / "exercise.py"
    if not exercise_path.is_file():
        raise MissingExercise(
            "exercise.py is missing. Open the question folder and keep the file name exercise.py."
        )
    inspector = inspector_for(exercise_dir)
    if not inspector.is_file():
        raise InfrastructureError("The exam check helper is missing.")
    with tempfile.TemporaryDirectory(prefix="py-exam-") as temp_name:
        temp = Path(temp_name)
        command_path = temp / "command.json"
        report_path = temp / "report.json"
        command_path.write_text(json.dumps(command), encoding="utf-8")
        try:
            result = _run_student(
                [
                    sys.executable,
                    str(inspector),
                    str(exercise_path),
                    str(report_path),
                    str(command_path),
                ],
                "",
                timeout,
                exercise_path.parent,
            )
        except ProgramTimeout:
            raise
        if not report_path.is_file():
            detail = _crash_message(result.stderr) if result.stderr else "The check could not read the exam report."
            if "not finished" in detail:
                raise ExerciseNotFinished(UNFINISHED_FUNCTION)
            raise InfrastructureError(detail)
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise InfrastructureError("The check could not read the exam report.") from error
    if not isinstance(report, dict) or "status" not in report:
        raise InfrastructureError("The exam report is missing its status.")
    return report


def _raise_status(report):
    status = report.get("status")
    if status == "not_finished":
        raise ExerciseNotFinished(UNFINISHED_FUNCTION)
    if status == "missing_function":
        raise MissingFunction(report.get("error") or "A required function is missing.")
    if status == "exception":
        error = report.get("error") or ""
        if "NotImplementedError" in error:
            raise ExerciseNotFinished(UNFINISHED_FUNCTION)
        raise ProgramError(
            "The program stopped with an error.\n" + error if error else "The program stopped with an error."
        )
    if status != "ok":
        raise InfrastructureError(report.get("error") or "The exam check did not produce a student result.")


def expect_exam_return(exercise_dir, function_name, args, expected, *, timeout=2, checked=None, hint=None, review=None):
    """Call one student function and compare a returned value, including lists."""
    try:
        report = run_exam_command(
            exercise_dir,
            {"op": "call", "name": function_name, "args": list(args)},
            timeout=timeout,
        )
        _raise_status(report)
        actual = unpack(report.get("result"))
        if type(actual) is not type(expected) or actual != expected:
            raise ReturnedValueMismatch(
                "Checked: the returned value.\n"
                "The returned value does not match.\n"
                f"Call: {function_name}{tuple(args)!r}\n"
                f"Expected: {expected!r} ({type(expected).__name__})\n"
                f"Got: {actual!r} ({type(actual).__name__})"
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_exam_print(exercise_dir, function_name, args, expected_printed, *, timeout=2, checked=None, hint=None, review=None):
    """Call one student function and compare the text it prints."""
    try:
        report = run_exam_command(
            exercise_dir,
            {"op": "call_print", "name": function_name, "args": list(args)},
            timeout=timeout,
        )
        _raise_status(report)
        actual = report.get("printed") or ""
        if actual != expected_printed:
            raise OutputMismatch(
                "Checked: the printed output.\n"
                "The printed output does not match.\n"
                "--- Expected ---\n"
                f"{expected_printed}"
                "--- Got ---\n"
                f"{actual}"
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_exam_main(exercise_dir, stdin_text, expected_printed, *, timeout=2, checked=None, hint=None, review=None):
    """Run main() with the given input and compare the printed text."""
    try:
        report = run_exam_command(
            exercise_dir,
            {"op": "main", "stdin": stdin_text},
            timeout=timeout,
        )
        _raise_status(report)
        actual = report.get("printed") or ""
        if actual != expected_printed:
            raise OutputMismatch(
                "Checked: the printed output.\n"
                "The printed output does not match.\n"
                "--- Input ---\n"
                f"{stdin_text if stdin_text else '(no input)'}\n"
                "--- Expected ---\n"
                f"{expected_printed}"
                "--- Got ---\n"
                f"{actual}"
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_exam_return_unchanged(
    exercise_dir,
    function_name,
    args,
    expected,
    *,
    preserve=0,
    timeout=2,
    checked=None,
    hint=None,
    review=None,
):
    """Call a function, compare the return value, and check that one argument stayed the same."""
    original = args[preserve]
    try:
        report = run_exam_command(
            exercise_dir,
            {"op": "call_mutate", "name": function_name, "args": list(args), "mutate": preserve},
            timeout=timeout,
        )
        _raise_status(report)
        actual = unpack(report.get("result"))
        if type(actual) is not type(expected) or actual != expected:
            raise ReturnedValueMismatch(
                "Checked: the returned value.\n"
                "The returned value does not match.\n"
                f"Call: {function_name}{tuple(args)!r}\n"
                f"Expected: {expected!r} ({type(expected).__name__})\n"
                f"Got: {actual!r} ({type(actual).__name__})"
            )
        kept = unpack(report.get("mutated"))
        if kept != original:
            raise ReturnedValueMismatch(
                "The original input was changed.\n"
                f"Expected: {original!r}\n"
                f"Got: {kept!r}"
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_exam_mutate(exercise_dir, function_name, args, *, timeout=2, checked=None, hint=None, review=None):
    """Call a function that changes its first argument. Return the changed value."""
    try:
        report = run_exam_command(
            exercise_dir,
            {"op": "call_mutate", "name": function_name, "args": list(args), "mutate": 0},
            timeout=timeout,
        )
        _raise_status(report)
        return unpack(report.get("mutated"))
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_construct_attrs(exercise_dir, class_name, args, expected_attrs, *, timeout=2, checked=None, hint=None, review=None):
    """Construct one object and compare the named public attributes."""
    try:
        report = run_exam_command(
            exercise_dir,
            {
                "op": "construct",
                "class": class_name,
                "args": list(args),
                "attrs": list(expected_attrs),
            },
            timeout=timeout,
        )
        _raise_status(report)
        stored = report.get("attrs") or {}
        for name, expected in expected_attrs.items():
            packed = stored.get(name)
            if packed == ["missing", None] or packed is None:
                raise ReturnedValueMismatch(f"Missing attribute.\n{class_name} should store {name}.")
            actual = unpack(packed)
            if type(actual) is not type(expected) or actual != expected:
                raise ReturnedValueMismatch(
                    "The stored value does not match.\n"
                    f"{name} should be {expected!r} ({type(expected).__name__}), "
                    f"got {actual!r} ({type(actual).__name__})."
                )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_method_return(
    exercise_dir,
    class_name,
    construct_args,
    method_name,
    args,
    expected,
    *,
    attrs=None,
    read_attrs=None,
    expected_attrs=None,
    timeout=2,
    checked=None,
    hint=None,
    review=None,
):
    """Construct an object, call one method, and compare the returned value."""
    try:
        report = run_exam_command(
            exercise_dir,
            {
                "op": "method",
                "class": class_name,
                "construct_args": list(construct_args),
                "attrs": attrs or {},
                "method": method_name,
                "args": list(args),
                "read_attrs": _read_attr_names(read_attrs, expected_attrs),
            },
            timeout=timeout,
        )
        _raise_status(report)
        actual = unpack(report.get("result"))
        if type(actual) is not type(expected) or actual != expected:
            raise ReturnedValueMismatch(
                "The returned value does not match.\n"
                f"Call: {method_name}{tuple(args)!r}\n"
                f"Expected: {expected!r} ({type(expected).__name__})\n"
                f"Got: {actual!r} ({type(actual).__name__})"
            )
        _assert_expected_attrs(report, expected_attrs)
        return report
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_method_print(
    exercise_dir,
    class_name,
    construct_args,
    method_name,
    args,
    expected_printed,
    *,
    attrs=None,
    timeout=2,
    checked=None,
    hint=None,
    review=None,
):
    """Construct an object, call one method, and compare the printed text."""
    try:
        report = run_exam_command(
            exercise_dir,
            {
                "op": "method",
                "class": class_name,
                "construct_args": list(construct_args),
                "attrs": attrs or {},
                "method": method_name,
                "args": list(args),
                "read_attrs": [],
            },
            timeout=timeout,
        )
        _raise_status(report)
        actual = report.get("printed") or ""
        if actual != expected_printed:
            raise OutputMismatch(
                "Checked: the printed output.\n"
                "The printed output does not match.\n"
                "--- Expected ---\n"
                f"{expected_printed}"
                "--- Got ---\n"
                f"{actual}"
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def visitor_record(full_name, age):
    return {"__class__": "Visitor", "full_name": full_name, "age": age}


def passenger_record(full_name, ticket):
    return {"__class__": "Passenger", "full_name": full_name, "ticket": ticket}


def _read_attr_names(read_attrs, expected_attrs):
    names = list(read_attrs or [])
    for name in expected_attrs or {}:
        if name not in names:
            names.append(name)
    return names


def _assert_expected_attrs(report, expected_attrs):
    if not expected_attrs:
        return
    stored = report.get("attrs") or {}
    for name, expected in expected_attrs.items():
        packed = stored.get(name)
        if packed == ["missing", None] or packed is None:
            raise ReturnedValueMismatch(f"Missing attribute.\nThe object should store {name}.")
        actual = unpack(packed)
        if name in {"visitors", "passengers"}:
            if not _same_named_objects(actual, expected):
                raise ReturnedValueMismatch(
                    "The stored objects do not match.\n"
                    f"Expected: {expected!r}\n"
                    f"Got: {actual!r}"
                )
            continue
        if type(actual) is not type(expected) or actual != expected:
            raise ReturnedValueMismatch(
                "The stored value does not match.\n"
                f"{name} should be {expected!r} ({type(expected).__name__}), "
                f"got {actual!r} ({type(actual).__name__})."
            )


def _same_named_objects(actual, expected):
    if not isinstance(actual, list) or len(actual) != len(expected):
        return False
    for got, want in zip(actual, expected):
        if not isinstance(got, dict) or not isinstance(want, dict):
            return False
        want_class = want.get("__class__")
        if got.get("__class__") not in {None, want_class}:
            return False
        for key, value in want.items():
            if key == "__class__":
                continue
            if got.get(key) != value:
                return False
    return True


def _same_visitors(actual, expected):
    return _same_named_objects(actual, expected)


def expect_methods(
    exercise_dir,
    class_name,
    construct_args,
    calls,
    expected_results,
    *,
    attrs=None,
    expected_attrs=None,
    timeout=2,
    checked=None,
    hint=None,
    review=None,
):
    """Call several methods on one object and compare results and stored state."""
    try:
        report = run_exam_command(
            exercise_dir,
            {
                "op": "methods",
                "class": class_name,
                "construct_args": list(construct_args),
                "attrs": attrs or {},
                "calls": list(calls),
                "read_attrs": list((expected_attrs or {}).keys()),
            },
            timeout=timeout,
        )
        _raise_status(report)
        packed_results = report.get("results") or []
        actual_results = [unpack(item) for item in packed_results]
        if actual_results != list(expected_results):
            raise ReturnedValueMismatch(
                "The returned values do not match.\n"
                f"Expected: {list(expected_results)!r}\n"
                f"Got: {actual_results!r}"
            )
        _assert_expected_attrs(report, expected_attrs)
        return report
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def workshop(code, topic, seats_taken, seats_total):
    return {
        "__type__": "object",
        "class": "Workshop",
        "construct": True,
        "args": [code, topic, seats_taken, seats_total],
        "attrs": {},
    }


def rental(rider, hours, bike_kind):
    return {
        "__type__": "object",
        "class": "Rental",
        "construct": True,
        "args": [rider, hours, bike_kind],
        "attrs": {},
    }


def visitor(full_name, age):
    return {
        "__type__": "object",
        "class": "Visitor",
        "construct": True,
        "args": [full_name, age],
        "attrs": {},
    }


def visit(visit_id, clinic, minutes, priority):
    return {
        "__type__": "object",
        "class": "Visit",
        "construct": True,
        "args": [visit_id, clinic, minutes, priority],
        "attrs": {},
    }


def lesson(student, minutes, level):
    return {
        "__type__": "object",
        "class": "Lesson",
        "construct": True,
        "args": [student, minutes, level],
        "attrs": {},
    }


def passenger(full_name, ticket):
    return {
        "__type__": "object",
        "class": "Passenger",
        "construct": True,
        "args": [full_name, ticket],
        "attrs": {},
    }


def bare_object(class_name, attrs):
    return {
        "__type__": "object",
        "class": class_name,
        "construct": False,
        "args": [],
        "attrs": attrs,
    }


def load_quiz_answers(answer_path):
    """Load the answers dictionary from a quiz file."""
    path = Path(answer_path)
    if not path.is_file():
        raise MissingExercise(
            "quiz_answers.py is missing. Keep the quiz answer file in the question folder."
        )
    try:
        source = path.read_text(encoding="utf-8")
        module = types.ModuleType("quiz_answers_student")
        module.__file__ = str(path)
        exec(compile(source, str(path), "exec"), module.__dict__)
    except Exception as error:
        raise ProgramError(
            "quiz_answers.py stopped with an error.\n" + str(error)
        ) from error
    answers = getattr(module, "answers", None)
    if not isinstance(answers, dict):
        raise AssertionError(
            "quiz_answers.py must keep a dictionary named answers."
        )
    return answers


def expect_quiz_choice(answer_path, part, expected, *, hint=None, review=None):
    """Check one multiple-choice answer. Do not print the correct choice."""
    try:
        answers = load_quiz_answers(answer_path)
        if part not in answers:
            raise ExerciseNotFinished(
                "The quiz is not finished. "
                f"Write an integer from 1 to 4 for part {part} in quiz_answers.py."
            )
        value = answers[part]
        if value is None:
            raise ExerciseNotFinished(
                "The quiz is not finished. "
                f"Write an integer from 1 to 4 for part {part} in quiz_answers.py."
            )
        if type(value) is not int or value < 1 or value > 4:
            raise AssertionError(
                f"Part {part} must be an integer from 1 to 4.\n"
                f"Got: {value!r} ({type(value).__name__})"
            )
        if value != expected:
            raise AssertionError(
                f"Part {part} is not correct.\n"
                f"Got: {value}"
            )
    except InfrastructureError:
        raise
    except AssertionError as error:
        _fail(type(error), str(error), f"the choice for part {part}", hint, review)


def expect_exam_answers_started(answer_path):
    """Check that written answers were started. Do not grade the words."""
    path = Path(answer_path)
    if not path.is_file():
        raise MissingExercise("answer.md is missing. Keep the answer file in the question folder.")
    text = path.read_text(encoding="utf-8")
    if "Answer:" not in text:
        raise AssertionError("answer.md must keep the line Answer:.")
    if "Write your explanation here." in text:
        raise AssertionError(
            "The explanation is not written yet. "
            "Open answer.md and replace 'Write your explanation here.' "
            "Pytest does not grade the words. "
            "It only checks that the placeholder is gone."
        )
