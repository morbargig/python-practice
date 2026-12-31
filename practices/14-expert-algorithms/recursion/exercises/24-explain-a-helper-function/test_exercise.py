from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the three returned values"
HINT = "Trace each listed call by hand. Then compare the four choices."
REVIEW = "A helper parameter can carry a value from one call to the next."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nfirst 12\nsecond 0\nzero 0\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
