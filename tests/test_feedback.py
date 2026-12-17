"""Tests for the shared exercise checks.

The stand-in programs are not student solutions.
"""

import pytest

from tests.support import (
    STUDENT_END,
    STUDENT_START,
    expect_output,
    expect_program,
    expect_student_region,
)

OLD_PRINT = (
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
