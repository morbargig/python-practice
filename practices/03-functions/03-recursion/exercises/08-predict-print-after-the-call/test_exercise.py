from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "A print after the recursive call happens when the later call returns."
REVIEW = "Call order and print order can be different."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "end\n1\n2\n3\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
