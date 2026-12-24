"""Tests for the shared exercise checks.

The stand-in programs are not student solutions.
"""

import pytest

import tempfile
from pathlib import Path

from tests.support import (
    STUDENT_END,
    STUDENT_START,
    expect_output,
    expect_program,
    expect_protected_unchanged,
    expect_student_region,
    inspect_program,
    run_program,
)

OLD_PRINT = (
    "Checked: the printed output.\n"
    "The printed output does not match.\n"
    "--- Input ---\n"
    "(no input)\n"
    "--- Expected ---\n"
    "ok\n"
    "--- Got ---\n"
    "no\n"
)
OLD_UNFINISHED = "The exercise is not finished. Write your program inside main()."

UNFINISHED = """\
def main():
    raise NotImplementedError

if __name__ == "__main__":
    main()
"""

PRINT_NO = """\
def main():
    label = "no"
    print(label)

if __name__ == "__main__":
    main()
"""

PRINT_OK = """\
def main():
    label = "ok"
    count = 1
    print(label)

if __name__ == "__main__":
    main()
"""

WRONG_COUNT = """\
def main():
    label = "ok"
    count = 2
    print(label)

if __name__ == "__main__":
    main()
"""

WRONG_NAME = """\
def main():
    label = "no"
    print("ok")

if __name__ == "__main__":
    main()
"""


def write_exercise(folder, source):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "exercise.py").write_text(source, encoding="utf-8")
    return folder


def region_source(entry='if __name__ == "__main__":\n    main()\n'):
    return (
        "def main():\n"
        f"    {STUDENT_START}\n"
        "    label = \"ok\"\n"
        f"    {STUDENT_END}\n"
        "\n"
        f"{entry}"
    )


def test_output_message_stays_the_same_without_notes(tmp_path):
    folder = write_exercise(tmp_path, PRINT_NO)
    with pytest.raises(AssertionError) as caught:
        expect_output(folder, "", "ok\n")
    assert str(caught.value) == OLD_PRINT


def test_unfinished_message_stays_the_same_without_notes(tmp_path):
    folder = write_exercise(tmp_path, UNFINISHED)
    with pytest.raises(AssertionError) as caught:
        expect_output(folder, "", "ok\n")
    assert str(caught.value) == OLD_UNFINISHED


def test_notes_name_the_check_without_guessing(tmp_path):
    folder = write_exercise(tmp_path, PRINT_NO)
    with pytest.raises(AssertionError) as caught:
        expect_output(
            folder,
            "",
            "ok\n",
            checked="the printed line",
            hint="Print the value from the task.",
            review="Read the exercise page.",
        )
    message = str(caught.value)
    assert message.startswith("Checked: the printed line\nResult: failed.\n\n")
    assert "The printed output does not match." in message
    assert "--- Expected ---\n" in message
    assert "ok\n" in message
    assert "--- Got ---\n" in message
    assert "no\n" in message
    assert "Hint: Print the value from the task." in message
    assert "Review: Read the exercise page." in message
    assert "because" not in message.lower()
    assert "forgot" not in message.lower()


def test_unfinished_program_keeps_the_hint(tmp_path):
    folder = write_exercise(tmp_path, UNFINISHED)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "ok\n",
            checked="the printed line",
            hint="Write the program inside main().",
            review="Read the exercise page.",
        )
    message = str(caught.value)
    assert "not finished" in message
    assert "Hint: Write the program inside main()." in message
    assert "Review: Read the exercise page." in message


def test_matching_program_passes_with_notes(tmp_path):
    folder = write_exercise(tmp_path, PRINT_OK)
    expect_program(
        folder,
        "",
        "ok\n",
        steps=[("label", "ok"), ("count", 1)],
        names={"label": "ok", "count": 1},
        checked="the printed line",
        hint="unused on success",
        review="unused on success",
    )


def test_steps_failure_shows_stored_names(tmp_path):
    folder = write_exercise(tmp_path, WRONG_COUNT)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "ok\n",
            steps=[("label", "ok"), ("count", 1)],
            checked="the stored names",
            hint="Check each stored value.",
            review="Trace the names by hand.",
        )
    message = str(caught.value)
    assert "do not follow the steps" in message
    assert "Checked: the stored names" in message
    assert "count = 1" in message
    assert "count = 2" in message
    assert "because" not in message.lower()


def test_names_failure_shows_expected_and_actual(tmp_path):
    folder = write_exercise(tmp_path, WRONG_NAME)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "ok\n",
            names={"label": "ok"},
            checked="the final value of label",
            hint="Check the stored value.",
            review="A variable keeps a value.",
        )
    message = str(caught.value)
    assert "Wrong stored value." in message
    assert "label should be 'ok' (str), got 'no' (str)." in message
    assert "Hint: Check the stored value." in message


def test_student_region_accepts_the_markers(tmp_path):
    expect_student_region(write_exercise(tmp_path, region_source()))


def test_student_region_accepts_single_quotes(tmp_path):
    entry = "if __name__ == '__main__':\n    main()\n"
    expect_student_region(write_exercise(tmp_path, region_source(entry)))


def test_missing_markers_name_the_study_aid(tmp_path):
    folder = write_exercise(tmp_path, PRINT_OK)
    with pytest.raises(AssertionError) as caught:
        expect_student_region(folder)
    message = str(caught.value)
    assert "Checked: the student edit region" in message
    assert "study aid" in message
    assert "security boundary" in message
    assert STUDENT_START in message
    assert STUDENT_END in message


CRASH = """\
def main():
    print(age)

if __name__ == "__main__":
    main()
"""

MISSING_NAME = """\
def main():
    print("ok")

if __name__ == "__main__":
    main()
"""

WRONG_TYPE = """\
def main():
    count = "1"
    print("ok")

if __name__ == "__main__":
    main()
"""

LOOP = """\
def main():
    while True:
        pass

if __name__ == "__main__":
    main()
"""

NESTED_MAIN = """\
def nested():
    def main():
        noise = "hidden"
        return noise
    return main()

def main():
    result = nested()
    label = result
    print(label)

if __name__ == "__main__":
    main()
"""

WRONG_SEQUENCE = """\
def main():
    called = "second"
    called = "first"
    print("first")

if __name__ == "__main__":
    main()
"""


def test_missing_entry_point_is_a_separate_check(tmp_path):
    source = (
        "def main():\n"
        f"    {STUDENT_START}\n"
        "    label = \"ok\"\n"
        f"    {STUDENT_END}\n"
    )
    folder = write_exercise(tmp_path, source)
    with pytest.raises(AssertionError) as caught:
        expect_student_region(folder)
    message = str(caught.value)
    assert "Checked: the entry point" in message
    assert "study aid" in message
    assert "other lines stayed the same" in message


def test_region_check_allows_a_change_outside_the_markers(tmp_path):
    template = region_source()
    folder = write_exercise(tmp_path, "# changed header\n" + template)
    expect_student_region(folder)
    with pytest.raises(AssertionError) as caught:
        expect_protected_unchanged(folder, template)
    message = str(caught.value)
    assert "Modified protected code." in message
    assert "not a security boundary" in message


def test_protected_comparison_allows_edits_inside_the_region(tmp_path):
    template = region_source()
    edited = template.replace('label = "ok"', 'label = "done"')
    expect_protected_unchanged(write_exercise(tmp_path, edited), template)


def test_missing_file_names_exercise_py(tmp_path):
    with pytest.raises(AssertionError) as caught:
        expect_output(tmp_path, "", "ok\n")
    message = str(caught.value)
    assert "exercise.py is missing" in message
    assert "Traceback" not in message


def test_runtime_error_hides_the_traceback(tmp_path):
    folder = write_exercise(tmp_path, CRASH)
    with pytest.raises(AssertionError) as caught:
        expect_output(folder, "", "ok\n")
    message = str(caught.value)
    assert "The program stopped with an error." in message
    assert "NameError" in message
    assert "Traceback" not in message


def test_traceback_stays_available_for_the_instructor(tmp_path, monkeypatch):
    monkeypatch.setenv("PY_PRACTICE_TRACEBACK", "1")
    folder = write_exercise(tmp_path, CRASH)
    with pytest.raises(AssertionError) as caught:
        expect_output(folder, "", "ok\n")
    message = str(caught.value)
    assert "--- Traceback ---" in message
    assert "NameError" in message


def test_inspected_runtime_error_names_the_exception(tmp_path):
    folder = write_exercise(tmp_path, CRASH)
    with pytest.raises(AssertionError) as caught:
        expect_program(folder, "", "ok\n")
    message = str(caught.value)
    assert "NameError" in message
    assert "Traceback (most recent call last)" not in message


def test_missing_variable_is_its_own_category(tmp_path):
    folder = write_exercise(tmp_path, MISSING_NAME)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "ok\n",
            names={"label": "ok"},
            checked="the final value of label",
            hint="Store the name from the task.",
            review="A variable is a name that keeps a value.",
        )
    message = str(caught.value)
    assert "Missing variable." in message
    assert "label should be 'ok' (str), got missing." in message
    assert "Hint: Store the name from the task." in message
    assert "because" not in message.lower()


def test_incorrect_type_is_its_own_category(tmp_path):
    folder = write_exercise(tmp_path, WRONG_TYPE)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "ok\n",
            names={"count": 1},
            checked="the final value of count",
            hint="Check the type of the stored value.",
            review="An integer and a string are different types.",
        )
    message = str(caught.value)
    assert "Incorrect type." in message
    assert "count should be 1 (int), got '1' (str)." in message
    assert "because" not in message.lower()


def test_timeout_does_not_guess_the_cause(tmp_path):
    folder = write_exercise(tmp_path, LOOP)
    with pytest.raises(AssertionError) as caught:
        run_program(folder, "", timeout=1)
    message = str(caught.value)
    assert "did not finish" in message
    assert "1 second" in message
    assert "loop may not" not in message.lower()
    assert "because" not in message.lower()


def test_timeout_removes_the_temporary_report(tmp_path):
    folder = write_exercise(tmp_path, LOOP)
    before = set(Path(tempfile.gettempdir()).glob("py-practice-*"))
    with pytest.raises(AssertionError):
        inspect_program(folder, "", timeout=1)
    after = set(Path(tempfile.gettempdir()).glob("py-practice-*"))
    assert after == before


def test_crash_removes_the_temporary_report(tmp_path):
    folder = write_exercise(tmp_path, CRASH)
    before = set(Path(tempfile.gettempdir()).glob("py-practice-*"))
    with pytest.raises(AssertionError):
        inspect_program(folder, "")
    after = set(Path(tempfile.gettempdir()).glob("py-practice-*"))
    assert after == before


def test_trace_ignores_a_nested_function_named_main(tmp_path):
    folder = write_exercise(tmp_path, NESTED_MAIN)
    actual, steps = inspect_program(folder, "")
    assert actual == "hidden\n"
    assert all(name != "noise" for name, _type_name, _value in steps)
    expect_program(
        folder,
        "",
        "hidden\n",
        names={"result": "hidden", "label": "hidden"},
    )


def test_call_sequence_failure_names_the_category(tmp_path):
    folder = write_exercise(tmp_path, WRONG_SEQUENCE)
    with pytest.raises(AssertionError) as caught:
        expect_program(
            folder,
            "",
            "first\n",
            steps=[("called", "first"), ("called", "second")],
            sequence=True,
            checked="the call sequence",
            hint="Each call runs the function. The definition does not.",
            review="Trace the calls by hand.",
        )
    message = str(caught.value)
    assert "Incorrect call sequence." in message
    assert "do not follow the steps" in message
    assert "called = 'first'" in message
    assert "called = 'second'" in message
    assert "because" not in message.lower()


def test_notes_do_not_change_a_passing_check(tmp_path):
    folder = write_exercise(tmp_path, PRINT_OK)
    expect_output(
        folder,
        "",
        "ok\n",
        checked="the printed line",
        hint="unused on success",
        review="unused on success",
    )
