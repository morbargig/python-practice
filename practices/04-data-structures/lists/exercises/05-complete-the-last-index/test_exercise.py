from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the last element"
HINT = "Print the element at last_index. Do not print last_index."
REVIEW = "The last index is one less than the length."

def test_last():
    expect_output(
        EXERCISE,
        '4\n7\n2\n',
        '2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_same():
    expect_output(
        EXERCISE,
        '5\n5\n5\n',
        '5\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_negative():
    expect_output(
        EXERCISE,
        '1\n0\n-4\n',
        '-4\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
