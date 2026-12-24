from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the three labeled lines for cat"
HINT = "Write one line for each index. Start at 0."
REVIEW = "An index is a position. A character is the letter at that position."


def test_cat_walk():
    expect_output(
        EXERCISE,
        '',
        'index 0 character c\nindex 1 character a\nindex 2 character t\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
