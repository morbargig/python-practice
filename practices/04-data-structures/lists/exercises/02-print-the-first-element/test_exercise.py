from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the first element"
HINT = "Store the three integers in a list. Print the element at index 0."
REVIEW = "The first index is 0. See the Lists page."

def test_first():
    expect_output(
        EXERCISE,
        '4\n7\n2\n',
        '4\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_same():
    expect_output(
        EXERCISE,
        '9\n9\n9\n',
        '9\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_negative():
    expect_output(
        EXERCISE,
        '-3\n1\n0\n',
        '-3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
