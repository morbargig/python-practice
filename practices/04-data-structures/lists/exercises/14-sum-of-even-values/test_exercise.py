from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the sum of the even values"
HINT = "Walk the list. Add a value when it is even."
REVIEW = "An accumulator starts at 0 before the loop. Zero is even."

def test_mixed():
    expect_output(
        EXERCISE,
        '5\n4\n7\n2\n3\n8\n',
        '14\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_none_even():
    expect_output(
        EXERCISE,
        '3\n1\n3\n5\n',
        '0\n',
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


def test_zero_and_negative():
    expect_output(
        EXERCISE,
        '3\n0\n-2\n5\n',
        '-2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
