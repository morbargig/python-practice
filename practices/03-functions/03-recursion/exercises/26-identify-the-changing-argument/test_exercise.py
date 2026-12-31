from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the changing-argument choice and the returned value"
HINT = "Read the base-case test. Then see which argument changes."
REVIEW = "A value is not an index."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nreturned 5\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
