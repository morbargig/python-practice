from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the first character"
HINT = "Read the string. Print the character at index 0."
REVIEW = "The first index is 0. See the Strings page."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        'c\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one_character():
    expect_output(
        EXERCISE,
        'a\n',
        'a\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_digit_start():
    expect_output(
        EXERCISE,
        '7up\n',
        '7\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
