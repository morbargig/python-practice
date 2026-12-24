from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "Write the first element, then the length, then the last element."
REVIEW = "An index is a position. An element is the value at that position."

def test_given_program():
    expect_output(
        EXERCISE,
        '',
        '4\n3\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
