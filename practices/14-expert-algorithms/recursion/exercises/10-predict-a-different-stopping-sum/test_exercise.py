from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed returned sum"
HINT = "Stop when n is less than 2. Add only the values that the calls receive."
REVIEW = "Return gives a value back. Print writes that value."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "16\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
