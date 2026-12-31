from pathlib import Path

from tests.support import expect_explanation_started, expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the choice and the three returned values"
HINT = "The function returns as soon as the current element equals the target."
REVIEW = "An index is not an element. `-1` means the target was not found."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "choice 2\nfound 0\nmissing -1\nempty -1\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_explanation_is_started():
    expect_explanation_started(EXERCISE / "answer.md")
