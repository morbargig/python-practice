from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "Trace each call. A print before the recursive call happens on the way down."
REVIEW = "Print writes a line. A recursive call is a different step."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "3\n2\n1\nend\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
