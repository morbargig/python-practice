"""Run one practice program and compare what it prints or returns.

After the data-types lesson, a check can also read the names stored in
main. The inspector reads the frame's local names. It does not call
locals(). Students still print the result. They do not call locals().

Parameters and Return checks a returned value. The helper runs
exercise.py in a separate process, calls the named function, and reads
a structured report. Students do not call the helper. A time limit
stops a long run. It is not a security sandbox.

Optional study notes can name the check, a hint, and a page to review.
The notes do not guess the cause.

These checks compare behavior. A restriction the program text must
follow, such as "do not use a list", stays with the instructor when the
printed lines cannot show it.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

INSPECTOR = Path(__file__).resolve().parent / "inspect_main.py"
RETURN_INSPECTOR = Path(__file__).resolve().parent / "inspect_return.py"
_STUDENT_ENV_KEEP = (
    "PATH",
    "HOME",
    "LANG",
    "LC_ALL",
    "LC_CTYPE",
    "LC_MESSAGES",
    "TMPDIR",
    "TMP",
    "TEMP",
    "SYSTEMROOT",
    "WINDIR",
    "USERPROFILE",
    "PATHEXT",
    "COMSPEC",
)

EXPLANATION_PLACEHOLDER = "Write your explanation here."
UNFINISHED_QUIZ = "The quiz is not finished. Choose an answer for every question in answers.json."
STUDENT_START = "# STUDENT CODE — START"
STUDENT_END = "# STUDENT CODE — END"
UNFINISHED = "The exercise is not finished. Write your program inside main()."
UNFINISHED_FUNCTION = (
    "The exercise is not finished. Write the function named in the exercise."
)
MISSING_FILE = (
    "exercise.py is missing. Open the exercise folder and keep the file name exercise.py."
)


class PracticeCheckError(AssertionError):
    """A public check failed. Pytest still treats this as a failed test."""


class OutputMismatch(PracticeCheckError):
    """The printed text is not the expected text."""


class ExerciseNotFinished(PracticeCheckError):
    """The starter still raises NotImplementedError."""


class ProgramError(PracticeCheckError):
    """The program stopped with an exception."""


class ProgramTimeout(PracticeCheckError):
    """The program did not finish within the time limit."""


class MissingExercise(PracticeCheckError):
    """exercise.py is not in the exercise folder."""


class StoredValueMismatch(PracticeCheckError):
    """A stored name has the right type and the wrong value."""


class MissingName(PracticeCheckError):
    """A required name was not stored in main."""


class StoredTypeMismatch(PracticeCheckError):
    """A stored name has a different type from the expected value."""


class StepMismatch(PracticeCheckError):
    """Stored changes are not in the expected order."""


class ProtectedTextMismatch(PracticeCheckError):
    """Lines outside the student region differ from the template."""


class ReturnedValueMismatch(PracticeCheckError):
    """The function returned a different value."""


class MissingFunction(PracticeCheckError):
    """The required function is not defined."""


class InfrastructureError(Exception):
    """The check itself could not run. This is not a student status."""


def _with_feedback(message, checked, hint, review):
    """Attach study notes to a failure. Do not guess the cause."""
    if checked is None and hint is None and review is None:
        return message
    parts = []
    if checked:
        parts.append(f"Checked: {checked}")
        parts.append("Result: failed.")
        parts.append("")
    parts.append(message.rstrip("\n"))
    if hint:
        parts.append("")
        parts.append(f"Hint: {hint}")
    if review:
        parts.append(f"Review: {review}")
    return "\n".join(parts) + "\n"


def _fail(error_type, message, checked=None, hint=None, review=None):
    raise error_type(_with_feedback(message, checked, hint, review)) from None


def _student_env():
    """Build a small environment for student code.

    Course credentials and GitHub tokens stay out of this environment.
    A timeout still is not a sandbox.
    """
    env = {}
    for key in _STUDENT_ENV_KEEP:
        value = os.environ.get(key)
        if value is not None:
            env[key] = value
    env["PYTHONUNBUFFERED"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return env


def _timeout_message(timeout):
    unit = "second" if timeout == 1 else "seconds"
    return (
        f"The program did not finish within {timeout} {unit}.\n"
        "The check stopped it."
    )


def _exception_line(stderr):
    """Return the exception line. Leave the traceback out of the student message."""
    summary = ""
    for line in stderr.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("Traceback"):
            continue
        if stripped.startswith("File ") or stripped.startswith("^"):
            continue
        if stripped.startswith("During handling"):
            continue
        summary = stripped
    return summary


def _stopped(summary, stderr=""):
    summary = (summary or "").strip()
    if not summary:
        text = "The program stopped with an error."
    elif "NotImplementedError" in summary:
        return UNFINISHED
    else:
        text = f"The program stopped with an error.\n{summary}"
    if os.environ.get("PY_PRACTICE_TRACEBACK") == "1" and stderr.strip():
        text += "\n--- Traceback ---\n" + stderr.strip()
    return text


def _crash_message(stderr):
    if "NotImplementedError" in stderr:
        return UNFINISHED
    return _stopped(_exception_line(stderr), stderr)


def _exercise_path(exercise_dir):
    exercise_path = Path(exercise_dir) / "exercise.py"
    if not exercise_path.is_file():
        raise MissingExercise(MISSING_FILE)
    return exercise_path


def _run_student(command, stdin_text, timeout, cwd):
    try:
        return subprocess.run(
            command,
            input=stdin_text,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=timeout,
            cwd=cwd,
            check=False,
            env=_student_env(),
        )
    except subprocess.TimeoutExpired as error:
        raise ProgramTimeout(_timeout_message(timeout)) from error


def run_program(exercise_dir, stdin_text, timeout=2):
    """Run exercise.py in a separate process. Return the printed text.

    The time limit stops a run that does not finish. The message does
    not decide why it ran too long.
    """
    exercise_path = _exercise_path(exercise_dir)
    result = _run_student(
        [sys.executable, str(exercise_path)],
        stdin_text,
        timeout,
        exercise_path.parent,
    )
    if result.returncode != 0:
        raise ProgramError(_crash_message(result.stderr))
    return result.stdout


def _output_mismatch(stdin_text, expected, actual):
    shown_input = stdin_text if stdin_text else "(no input)\n"
    return (
        "Checked: the printed output.\n"
        "The printed output does not match.\n"
        "--- Input ---\n"
        f"{shown_input}"
        "--- Expected ---\n"
        f"{expected}"
        "--- Got ---\n"
        f"{actual}"
    )


def _expect_output(exercise_dir, stdin_text, expected):
    """Fail with the input, the expected text, and the printed text."""
    actual = run_program(exercise_dir, stdin_text)
    if actual != expected:
        raise OutputMismatch(_output_mismatch(stdin_text, expected, actual))


def expect_output(exercise_dir, stdin_text, expected, *, checked=None, hint=None, review=None):
    """Check printed text. Optional notes name the check, a hint, and a review."""
    try:
        _expect_output(exercise_dir, stdin_text, expected)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def inspect_program(exercise_dir, stdin_text, timeout=2):
    """Run main() and return the printed text and each stored change.

    A change is the name, the type name, and the value, in order.
    Only the main function object is traced. The temporary report is
    removed when the check ends, including when the program fails.
    """
    exercise_path = _exercise_path(exercise_dir)
    with tempfile.TemporaryDirectory(prefix="py-practice-") as temp_name:
        report_path = Path(temp_name) / "report.json"
        result = _run_student(
            [sys.executable, str(INSPECTOR), str(exercise_path), str(report_path)],
            stdin_text,
            timeout,
            exercise_path.parent,
        )
        if not report_path.is_file():
            raise ProgramError(_crash_message(result.stderr))
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            raise ProgramError("The check could not read the program report.") from None
    error_name = report.get("error")
    if error_name == "not_finished":
        raise ExerciseNotFinished(UNFINISHED)
    if error_name:
        raise ProgramError(_stopped(error_name))
    if result.returncode != 0:
        raise ProgramError(_crash_message(result.stderr))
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


def _expect_program(exercise_dir, stdin_text, printed, steps=None, names=None, sequence=False):
    """Check the printed result and, when asked, the names stored in main.

    steps is the order of changes for the names in that list. Other names
    are allowed. names checks the final value of each listed name.
    sequence=True means those stored changes stand for a call sequence.
    """
    actual, recorded = inspect_program(exercise_dir, stdin_text)
    if actual != printed:
        raise OutputMismatch(_output_mismatch(stdin_text, printed, actual))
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
            lead = "Incorrect call sequence.\n" if sequence else ""
            raise StepMismatch(
                f"{lead}"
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
                if got is None:
                    kind = "Missing variable"
                    error_type = MissingName
                    shown = "missing"
                elif got[0] != type_name:
                    kind = "Incorrect type"
                    error_type = StoredTypeMismatch
                    shown = f"{got[1]!r} ({got[0]})"
                else:
                    kind = "Wrong stored value"
                    error_type = StoredValueMismatch
                    shown = f"{got[1]!r} ({got[0]})"
                raise error_type(
                    f"{kind}.\n{name} should be {packed!r} ({type_name}), got {shown}."
                )


def expect_program(
    exercise_dir,
    stdin_text,
    printed,
    steps=None,
    names=None,
    *,
    checked=None,
    hint=None,
    review=None,
    sequence=False,
):
    """Check printed text and stored names. Optional notes explain a failure.

    checked, hint, and review are study notes. They are omitted for the
    exercises that still use the shorter message. The notes do not guess
    why the program failed.

    sequence=True labels a failed step list as a call sequence. The stored
    names are still the published contract for that exercise. Ordinary
    solutions do not add a name only for the test unless the exercise
    already asks for that name.
    """
    try:
        _expect_program(
            exercise_dir,
            stdin_text,
            printed,
            steps,
            names,
            sequence=sequence,
        )
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def _entry_point_at(source):
    """Return the index of a main() call under if __name__, or -1."""
    for quote in ('"', "'"):
        marker = f"if __name__ == {quote}__main__{quote}:"
        index = source.find(marker)
        if index < 0:
            continue
        after = source[index + len(marker):].lstrip(" \t\r\n")
        if after.startswith("main()"):
            return index
    return -1


def _outside_text(source):
    """Return the file text with the student lines replaced by one marker.

    The comparison is text. It is optional. It is not a security boundary.
    """
    start_at = source.find(STUDENT_START)
    end_at = source.find(STUDENT_END)
    if start_at < 0 or end_at < 0 or end_at < start_at:
        return None
    prefix = source[: start_at + len(STUDENT_START)]
    suffix = source[end_at:]
    return prefix + "\n<student-lines>\n" + suffix


def expect_student_region(exercise_dir):
    """Check the edit markers in exercise.py.

    This is a study aid. It is not a security boundary. A student can
    remove the comments. The check then asks for the comments back.

    The check does not compare the other lines. A change above main(),
    or between the markers and the entry point, can still pass this
    check. Comments do not protect the file.
    """
    path = _exercise_path(exercise_dir)
    source = path.read_text(encoding="utf-8")
    start_at = source.find(STUDENT_START)
    end_at = source.find(STUDENT_END)
    main_at = source.find("def main():")
    if main_at < 0 or start_at < 0 or end_at < 0 or not (main_at < start_at < end_at):
        raise ProtectedTextMismatch(
            "Checked: the student edit region in exercise.py\n"
            "Result: failed.\n"
            "\n"
            "Keep these two comment lines inside main(), in this order:\n"
            f"{STUDENT_START}\n"
            f"{STUDENT_END}\n"
            "\n"
            "Write your program between the two comments.\n"
            "This check is a study aid. It is not a security boundary.\n"
            "It does not check that the other lines stayed the same.\n"
            "\n"
            "Hint: Put the two comment lines back inside main().\n"
            "Review: The exercise page names the lines you may edit.\n"
        )
    if _entry_point_at(source) < end_at:
        raise ProtectedTextMismatch(
            "Checked: the entry point at the bottom of exercise.py\n"
            "Result: failed.\n"
            "\n"
            "Keep the last lines that call main() when you run the file.\n"
            "This check is a study aid. It is not a security boundary.\n"
            "It does not check that the other lines stayed the same.\n"
            "\n"
            "Hint: Restore the if __name__ block under the student region.\n"
            "Review: Running python exercise.py calls main().\n"
        )


def expect_protected_unchanged(exercise_dir, template):
    """Compare the lines outside the student region with a template.

    Optional. Beginner exercises do not call this. The marker check is
    enough visual guidance for those exercises.

    This compares text. It is not a security boundary. It does not stop
    an edit. It fails when the lines outside the region differ.
    """
    source = _exercise_path(exercise_dir).read_text(encoding="utf-8")
    actual = _outside_text(source)
    expected = _outside_text(template)
    if actual is None or expected is None:
        raise ProtectedTextMismatch(
            "Checked: the lines outside the student region\n"
            "Result: failed.\n"
            "\n"
            "Modified protected code.\n"
            "The student region comments are missing, so the outside lines cannot be compared.\n"
            "This check compares text. It is not a security boundary.\n"
            "\n"
            "Hint: Put the two comment lines back, then restore the lines outside them.\n"
            "Review: The exercise page names the lines you may edit.\n"
        )
    if actual != expected:
        raise ProtectedTextMismatch(
            "Checked: the lines outside the student region\n"
            "Result: failed.\n"
            "\n"
            "Modified protected code.\n"
            "The lines outside the student region changed.\n"
            "This check compares text. It is not a security boundary.\n"
            "\n"
            "Hint: Put back the lines above and below the student region.\n"
            "Review: The exercise page names the lines you may edit.\n"
        )


def _unpack_returned(type_name, value):
    if type_name == "NoneType":
        return None
    if type_name in {"bool", "int", "float", "str"}:
        return value
    if type_name == "list":
        return [_unpack_returned(item_type, item_value) for item_type, item_value in value]
    return None


def _returned_mismatch(function_name, args, expected, actual, actual_type):
    shown_args = ", ".join(repr(value) for value in args)
    return (
        "Checked: the returned value.\n"
        "The returned value does not match.\n"
        f"Call: {function_name}({shown_args})\n"
        f"Expected: {expected!r} ({type(expected).__name__})\n"
        f"Got: {actual!r} ({actual_type})"
    )


def call_student_function(exercise_dir, function_name, args, timeout=2):
    """Run one student function in a separate process.

    Return the structured report. Raise ProgramTimeout when the time
    limit stops the run. Raise InfrastructureError when the report
    cannot be read.
    """
    exercise_path = _exercise_path(exercise_dir)
    if not RETURN_INSPECTOR.is_file():
        raise InfrastructureError("The return check helper is missing.")
    with tempfile.TemporaryDirectory(prefix="py-practice-return-") as temp_name:
        report_path = Path(temp_name) / "report.json"
        try:
            result = _run_student(
                [
                    sys.executable,
                    str(RETURN_INSPECTOR),
                    str(exercise_path),
                    str(report_path),
                    function_name,
                    json.dumps(list(args)),
                ],
                "",
                timeout,
                exercise_path.parent,
            )
        except ProgramTimeout:
            raise
        if not report_path.is_file():
            detail = _exception_line(result.stderr) or "The check could not read the return report."
            raise InfrastructureError(detail)
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            raise InfrastructureError("The check could not read the return report.") from error
    if not isinstance(report, dict) or "status" not in report:
        raise InfrastructureError("The return report is missing its status.")
    return report


def expect_return(
    exercise_dir,
    function_name,
    args,
    expected,
    *,
    timeout=2,
    checked=None,
    hint=None,
    review=None,
):
    """Call one student function and compare the returned value.

    The student function runs in a separate process with a time limit.
    Several calls belong in several tests, or in one test that calls this
    helper more than once. A printed line is not the returned value.
    """
    try:
        report = call_student_function(
            exercise_dir, function_name, args, timeout=timeout
        )
        status = report.get("status")
        if status == "not_finished":
            raise ExerciseNotFinished(UNFINISHED_FUNCTION)
        if status == "missing_function":
            raise MissingFunction(
                f"Missing function.\nDefine {function_name} in exercise.py."
            )
        if status == "exception":
            raise ProgramError(_stopped(report.get("error") or ""))
        if status != "ok":
            raise InfrastructureError(
                report.get("error") or "The return check did not produce a student result."
            )
        actual_type = report.get("type") or "unknown"
        actual = _unpack_returned(actual_type, report.get("value"))
        if actual_type != type(expected).__name__ or actual != expected:
            raise ReturnedValueMismatch(
                _returned_mismatch(function_name, args, expected, actual, actual_type)
            )
    except InfrastructureError:
        raise
    except ProgramTimeout as error:
        _fail(ProgramTimeout, str(error), checked, hint, review)
    except AssertionError as error:
        _fail(type(error), str(error), checked, hint, review)


def expect_return_unchanged(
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
        report = call_student_function(
            exercise_dir, function_name, args, timeout=timeout
        )
        status = report.get("status")
        if status == "not_finished":
            raise ExerciseNotFinished(UNFINISHED_FUNCTION)
        if status == "missing_function":
            raise MissingFunction(
                f"Missing function.\nDefine {function_name} in exercise.py."
            )
        if status == "exception":
            raise ProgramError(_stopped(report.get("error") or ""))
        if status != "ok":
            raise InfrastructureError(
                report.get("error") or "The return check did not produce a student result."
            )
        actual_type = report.get("type") or "unknown"
        actual = _unpack_returned(actual_type, report.get("value"))
        if actual_type != type(expected).__name__ or actual != expected:
            raise ReturnedValueMismatch(
                _returned_mismatch(function_name, args, expected, actual, actual_type)
            )
        packed_args = report.get("args")
        if not isinstance(packed_args, list) or preserve >= len(packed_args):
            raise InfrastructureError("The return check did not report the arguments.")
        kept_type, kept_value = packed_args[preserve]
        kept = _unpack_returned(kept_type, kept_value)
        if kept != original:
            raise ReturnedValueMismatch(
                "Checked: the original input.\n"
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


def _quiz_folder(path):
    folder = Path(path)
    if folder.is_file():
        return folder.parent
    return folder


def expect_quiz(exercise_folder, expected, *, hint=None, review=None):
    """Grade every quiz question. Do not print the correct choices."""
    from tests.quiz import QuizError, grade_quiz, load_answers, load_quiz

    folder = _quiz_folder(exercise_folder)
    try:
        quiz = load_quiz(folder / "quiz.json")
        answers = load_answers(folder / "answers.json")
        report = grade_quiz(quiz, answers, expected)
    except QuizError as error:
        message = str(error)
        if "is missing" in message:
            raise MissingExercise(message) from error
        raise AssertionError(message) from error
    if report["unanswered"]:
        raise ExerciseNotFinished(UNFINISHED_QUIZ)
    if report["incorrect"]:
        names = [
            item["id"]
            for item in report["questions"]
            if item["status"] == "incorrect"
        ]
        _fail(
            AssertionError,
            "A quiz answer is not correct.\n"
            f"Questions: {', '.join(names)}",
            "the quiz answers",
            hint,
            review,
        )


def expect_quiz_question(exercise_folder, question_id, expected, *, hint=None, review=None):
    """Grade one quiz question. Do not print the correct choice."""
    from tests.quiz import QuizError, load_answers, load_quiz, normalize_choice, question_map

    folder = _quiz_folder(exercise_folder)
    try:
        quiz = load_quiz(folder / "quiz.json")
        answers = load_answers(folder / "answers.json")
        questions = question_map(quiz)
        if question_id not in questions:
            raise QuizError(f"quiz.json has no question {question_id}.")
        extra = sorted(set(answers) - set(questions))
        if extra:
            raise QuizError(
                "answers.json has unexpected question ids: " + ", ".join(extra)
            )
        question = questions[question_id]
        choice = normalize_choice(question, answers.get(question_id))
        key = expected
        if question["type"] == "multiple-select":
            key = frozenset(expected)
    except QuizError as error:
        message = str(error)
        if "is missing" in message:
            raise MissingExercise(message) from error
        raise AssertionError(message) from error
    if choice is None:
        raise ExerciseNotFinished(
            f"The quiz is not finished. Choose an answer for question {question_id} in answers.json."
        )
    if choice != key:
        _fail(
            AssertionError,
            f"Question {question_id} is not correct.",
            f"the choice for question {question_id}",
            hint,
            review,
        )


def expect_quiz_started(exercise_folder):
    """Fail when answers.json still has only unanswered placeholders."""
    from tests.quiz import QuizError, load_answers, load_quiz

    folder = _quiz_folder(exercise_folder)
    try:
        quiz = load_quiz(folder / "quiz.json")
        answers = load_answers(folder / "answers.json")
    except QuizError as error:
        raise AssertionError(str(error)) from error
    if all(answers.get(question["id"]) in (None, [], "") for question in quiz["questions"]):
        raise ExerciseNotFinished(UNFINISHED_QUIZ)


def expect_explanation_started(answer_path):
    """Check that a written answer was started. Do not grade the words."""
    path = Path(answer_path)
    if not path.is_file():
        raise MissingExercise("answer.md is missing. Keep the explanation file in the exercise folder.")
    text = path.read_text(encoding="utf-8")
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
