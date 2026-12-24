from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "each character on its own line"
HINT = "Walk the string with a for loop. Print one character per line."
REVIEW = "A for loop can visit each character in a string."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        'c\no\nd\ne\n',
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


def test_empty():
    expect_output(
        EXERCISE,
        '\n',
        '',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_with_space():
    expect_output(
        EXERCISE,
        'a b\n',
        'a\n \nb\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
