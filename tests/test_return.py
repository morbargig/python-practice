"""Tests for the returned-value check.

The stand-in programs are not student solutions.
"""

import pytest

from tests.support import (
    ExerciseNotFinished,
    InfrastructureError,
    MissingFunction,
    ProgramError,
    ProgramTimeout,
    ReturnedValueMismatch,
    call_student_function,
    expect_return,
    expect_return_unchanged,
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

WRONG_SUM = """\
def add(left, right):
    return 0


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

RAISES = """\
def add(left, right):
    raise ValueError("bad add")


def main():
    print(add(2, 3))


if __name__ == "__main__":
    main()
"""

LOOPS = """\
def add(left, right):
    while True:
        pass


def main():
    print(add(2, 3))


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
    report = call_student_function(folder, "add", (2, 3))
    assert report["status"] == "ok"
    assert report["type"] == "int"
    assert report["value"] == 5


def test_unfinished_function_is_unresolved(tmp_path):
    folder = write_exercise(tmp_path, UNFINISHED)
    with pytest.raises(ExerciseNotFinished) as caught:
        expect_return(folder, "add", (2, 3), 5)
    assert "not finished" in str(caught.value)
    assert "Write the function named in the exercise." in str(caught.value)
    report = call_student_function(folder, "add", (2, 3))
    assert report["status"] == "not_finished"


def test_wrong_returned_value_fails(tmp_path):
    folder = write_exercise(tmp_path, WRONG_SUM)
    with pytest.raises(ReturnedValueMismatch) as caught:
        expect_return(folder, "add", (2, 3), 5)
    message = str(caught.value)
    assert "Expected: 5 (int)" in message
    assert "Got: 0 (int)" in message


def test_print_instead_of_return_shows_none(tmp_path):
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
    report = call_student_function(folder, "add", (2, 3))
    assert report["status"] == "missing_function"


def test_function_exception_fails(tmp_path):
    folder = write_exercise(tmp_path, RAISES)
    with pytest.raises(ProgramError) as caught:
        expect_return(folder, "add", (2, 3), 5)
    message = str(caught.value)
    assert "The program stopped with an error." in message
    assert "ValueError: bad add" in message
    report = call_student_function(folder, "add", (2, 3))
    assert report["status"] == "exception"


def test_infinite_loop_times_out(tmp_path):
    folder = write_exercise(tmp_path, LOOPS)
    with pytest.raises(ProgramTimeout) as caught:
        expect_return(folder, "add", (2, 3), 5, timeout=1)
    assert "did not finish" in str(caught.value)


def test_missing_helper_is_infrastructure(tmp_path, monkeypatch):
    folder = write_exercise(tmp_path, RETURNS_SUM)
    monkeypatch.setattr("tests.support.RETURN_INSPECTOR", tmp_path / "missing-inspector.py")
    with pytest.raises(InfrastructureError) as caught:
        expect_return(folder, "add", (2, 3), 5)
    assert "missing" in str(caught.value).lower()


RETURNS_LIST = """\
def first_two(numbers):
    kept = []
    kept.append(numbers[0])
    kept.append(numbers[1])
    return kept
"""


WRONG_LIST = """\
def first_two(numbers):
    return []
"""


def test_returned_list_passes(tmp_path):
    folder = write_exercise(tmp_path, RETURNS_LIST)
    expect_return(folder, "first_two", ([4, 7, 2],), [4, 7])
    expect_return(folder, "first_two", ([8, 1],), [8, 1])
    report = call_student_function(folder, "first_two", ([4, 7, 2],))
    assert report["status"] == "ok"
    assert report["type"] == "list"
    assert report["value"] == [["int", 4], ["int", 7]]


def test_wrong_returned_list_fails(tmp_path):
    folder = write_exercise(tmp_path, WRONG_LIST)
    with pytest.raises(ReturnedValueMismatch) as caught:
        expect_return(folder, "first_two", ([4, 7, 2],), [4, 7])
    message = str(caught.value)
    assert "Expected: [4, 7] (list)" in message
    assert "Got: [] (list)" in message


def test_changed_list_argument_fails_unchanged_check(tmp_path):
    folder = write_exercise(
        tmp_path,
        """\
def keep_even(numbers):
    numbers.append(0)
    return [value for value in numbers if value % 2 == 0]
""",
    )
    with pytest.raises(ReturnedValueMismatch) as caught:
        expect_return_unchanged(folder, "keep_even", ([4, 7, 2],), [4, 2, 0])
    assert "The original input was changed." in str(caught.value)


def test_unchanged_list_argument_passes(tmp_path):
    folder = write_exercise(
        tmp_path,
        """\
def keep_even(numbers):
    result = []
    for value in numbers:
        if value % 2 == 0:
            result.append(value)
    return result
""",
    )
    expect_return_unchanged(folder, "keep_even", ([4, 7, 2],), [4, 2])


def test_student_process_does_not_receive_github_token(tmp_path, monkeypatch):
    folder = write_exercise(
        tmp_path,
        """\
import os

def add(left, right):
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        return token
    return left + right
""",
    )
    monkeypatch.setenv("GITHUB_TOKEN", "secret-token")
    expect_return(folder, "add", (2, 3), 5)
