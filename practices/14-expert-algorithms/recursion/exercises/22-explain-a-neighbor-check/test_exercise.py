from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the three Boolean results"
HINT = "Trace each neighbor pair. Stop early only when the greater-than test is True."
REVIEW = "Greater than is not greater than or equal to."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nfirst True\nsecond False\nempty True\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
