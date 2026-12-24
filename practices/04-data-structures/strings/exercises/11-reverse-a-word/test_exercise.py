from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the reversed word"
HINT = "Start with an empty string. Add characters from the last index down to 0."
REVIEW = "Build a new string. Do not change the original word in place."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        'edoc\n',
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
        '\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_noon():
    expect_output(
        EXERCISE,
        'noon\n',
        'noon\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_ab():
    expect_output(
        EXERCISE,
        'ab\n',
        'ba\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
