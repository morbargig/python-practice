from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the list walk"
HINT = "The print happens after the recursive call. The last index is printed first."
REVIEW = "An index is not an element. The first index is 0."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "end\n2 7\n1 2\n0 9\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
