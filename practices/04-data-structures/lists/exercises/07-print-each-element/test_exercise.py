from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "each element on its own line"
HINT = "Walk the list. Print each element."
REVIEW = "A loop can visit every element. See the Lists page."

def test_three():
    expect_output(
        EXERCISE,
        '3\n4\n7\n2\n',
        '4\n7\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '0\n',
        '',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one():
    expect_output(
        EXERCISE,
        '1\n8\n',
        '8\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
