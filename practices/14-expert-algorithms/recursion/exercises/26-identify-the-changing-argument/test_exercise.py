from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the changing-argument choice and the returned value"
HINT = "The base case compares index with the length. Follow index on each call."
REVIEW = "The argument that moves toward the base case is the one the stop test reads."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nreturned 5\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
