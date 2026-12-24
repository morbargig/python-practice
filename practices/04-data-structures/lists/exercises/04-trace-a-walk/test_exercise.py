from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the three labeled lines for the list"
HINT = "Write one labeled line for each index, starting at 0."
REVIEW = "An element is not a position. Trace one pass at a time."

def test_walk():
    expect_output(
        EXERCISE,
        '',
        'index 0 element 4\nindex 1 element 7\nindex 2 element 2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
