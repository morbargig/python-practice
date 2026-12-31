from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the two returned values"
HINT = "Keep the larger of the last digit and the result from the rest."
REVIEW = "Remainder gives the last digit. Integer division drops that digit."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 3\ncheck 274 7\ncheck 90 9\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
