from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the two returned values"
HINT = "Trace process on 305. Then check the same rule on 0."
REVIEW = "A function name does not prove the purpose. Trace the base case."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nprocess 305 3\nprocess 0 1\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
