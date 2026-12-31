from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed digits"
HINT = "Print the last digit first. Then walk the remaining number."
REVIEW = "Integer division and remainder are different operations."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "8\n0\n5\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
