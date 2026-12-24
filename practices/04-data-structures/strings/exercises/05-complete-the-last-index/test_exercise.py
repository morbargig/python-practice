from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the last character"
HINT = "Print the character at last_index."
REVIEW = "The last index is the length minus 1."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        'e\n',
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


def test_moon():
    expect_output(
        EXERCISE,
        'moon\n',
        'n\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
