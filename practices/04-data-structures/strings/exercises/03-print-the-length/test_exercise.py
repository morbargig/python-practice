from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the length of the string"
HINT = "Print len of the string. An empty line has length 0."
REVIEW = "Length is how many characters the string has. See the length page."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        '4\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one_character():
    expect_output(
        EXERCISE,
        'a\n',
        '1\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_with_space():
    expect_output(
        EXERCISE,
        'a b\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
