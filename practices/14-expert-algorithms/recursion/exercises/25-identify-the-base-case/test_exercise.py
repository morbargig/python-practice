from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the base-case choice and the two returned values"
HINT = "Find the condition that stops the calls. Then add the values from 4 down to 1."
REVIEW = "The base case is the call that stops."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 1\nclimb 1 1\nclimb 4 10\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
