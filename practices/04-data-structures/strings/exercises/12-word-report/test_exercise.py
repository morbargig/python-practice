from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four report lines"
HINT = "Print length, first character, last character, then the reversed word."
REVIEW = "Join the length, the ends, and a new reversed string."


def test_code():
    expect_output(
        EXERCISE,
        'code\n',
        '4\nc\ne\nedoc\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one_character():
    expect_output(
        EXERCISE,
        'a\n',
        '1\na\na\na\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_noon():
    expect_output(
        EXERCISE,
        'noon\n',
        '4\nn\nn\nnoon\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_ab():
    expect_output(
        EXERCISE,
        'ab\n',
        '2\na\nb\nba\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
