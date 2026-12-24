from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the new string without spaces"
HINT = "Start with an empty string. Add each character that is not a space."
REVIEW = "Build a new string. Leave the original text unchanged."


def test_three_words():
    expect_output(
        EXERCISE,
        'a b c\n',
        'abc\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_no_spaces():
    expect_output(
        EXERCISE,
        'code\n',
        'code\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_two_spaces():
    expect_output(
        EXERCISE,
        'a  b\n',
        'ab\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_only_spaces():
    expect_output(
        EXERCISE,
        '   \n',
        '\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '\n',
        '\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
