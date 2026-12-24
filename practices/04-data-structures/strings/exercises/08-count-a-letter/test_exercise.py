from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "how many times the letter appears"
HINT = "Walk the string. Add 1 when a character equals the letter."
REVIEW = "A counter starts at 0 before the loop. Equal uses ==."


def test_banana():
    expect_output(
        EXERCISE,
        'banana\na\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_missing():
    expect_output(
        EXERCISE,
        'code\nz\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_case():
    expect_output(
        EXERCISE,
        'Apple\na\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '\na\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_all_match():
    expect_output(
        EXERCISE,
        'aaa\na\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
