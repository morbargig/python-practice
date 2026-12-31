from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the three returned values"
HINT = "Walk each index and compare it with the next element."
REVIEW = "Adjacent elements share a side. A value is not an index."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nfirst 3\nsecond 0\nempty 0\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
