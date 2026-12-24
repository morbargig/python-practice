from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "Write the character, then the length, then the last character."
REVIEW = "An index is a position. A character is the value at that position."


def test_given_program():
    expect_output(
        EXERCISE,
        '',
        'c\n4\ne\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
