"""Tests for the returned-value check.

The stand-in programs are not student solutions.
"""

import pytest

from tests.support import (
    ExerciseNotFinished,
    MissingFunction,
    ReturnedValueMismatch,
    expect_return,
)


UNFINISHED = """\
def add(left, right):
    raise NotImplementedError


def main():
    print(add(2, 3))


if __name__ == "__main__":
    main()
"""

RETURNS_SUM = """\
def add(left, right):
    return left + right


def main():
    print(add(2, 3))


if __name__ == "__main__":
    main()
"""

PRINTS_SUM = """\
def add(left, right):
    print(left + right)


def main():
    add(2, 3)


if __name__ == "__main__":
    main()
"""

MISSING = """\
def main():
    print(5)


if __name__ == "__main__":
    main()
"""


def write_exercise(folder, source):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "exercise.py").write_text(source, encoding="utf-8")
    return folder


def test_returned_sum_passes(tmp_path):
    folder = write_exercise(tmp_path, RETURNS_SUM)
    expect_return(folder, "add", (2, 3), 5)
    expect_return(folder, "add", (0, 0), 0)
    expect_return(folder, "add", (-1, 4), 3)


def test_unfinished_function_is_unresolved(tmp_path):
    folder = write_exercise(tmp_path, UNFINISHED)
    with pytest.raises(ExerciseNotFinished) as caught:
        expect_return(folder, "add", (2, 3), 5)
    assert "not finished" in str(caught.value)
    assert "Write the function named in the exercise." in str(caught.value)


def test_print_instead_of_return_shows_none(tmp_path, capsys):
    folder = write_exercise(tmp_path, PRINTS_SUM)
    with pytest.raises(ReturnedValueMismatch) as caught:
        expect_return(
            folder,
            "add",
            (2, 3),
            5,
            checked="the returned value",
            hint="return gives a value back. print writes a line and gives back None.",
            review="Tell print from return.",
        )
    message = str(caught.value)
    assert capsys.readouterr().out == "5\n"
    assert "Checked: the returned value" in message
    assert "Expected: 5 (int)" in message
    assert "Got: None (NoneType)" in message
    assert "Hint:" in message
    assert "Review:" in message
    assert "because" not in message.lower()


def test_missing_function_is_named(tmp_path):
    folder = write_exercise(tmp_path, MISSING)
    with pytest.raises(MissingFunction) as caught:
        expect_return(folder, "add", (2, 3), 5)
    assert "Define add in exercise.py." in str(caught.value)
