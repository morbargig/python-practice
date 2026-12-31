from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "Trace the calls down to the base case, then trace the returns."
REVIEW = "A line after the recursive call waits until that call returns."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "in 3\nin 2\nmid\nout 2\nout 3\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
