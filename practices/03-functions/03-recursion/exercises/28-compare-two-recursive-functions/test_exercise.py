from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four compared returned values"
HINT = "Trace left and right separately. Do not reuse one sum for both functions."
REVIEW = "A similar base case does not make two recursive steps the same."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "left 5 9\nright 5 15\nleft 6 12\nright 6 21\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
