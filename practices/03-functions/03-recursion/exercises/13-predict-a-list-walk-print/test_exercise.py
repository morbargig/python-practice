from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the list walk"
HINT = "Trace the calls by hand. Then write the printed lines."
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
