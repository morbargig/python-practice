from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the length of the list"
HINT = "Store the N integers in a list. Print len of that list."
REVIEW = "The length is how many elements the list has. See the Lists page."

def test_three():
    expect_output(
        EXERCISE,
        '3\n4\n7\n2\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '0\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one():
    expect_output(
        EXERCISE,
        '1\n8\n',
        '1\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
