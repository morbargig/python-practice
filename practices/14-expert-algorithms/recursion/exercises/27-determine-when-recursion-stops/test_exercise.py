from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four stop-condition results"
HINT = "Trace first(-1) and second(-1) separately. Equal is not the same as less than or equal to."
REVIEW = "Read each base-case test. Equal is not the same as less than or equal to."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "first 3 6\nsecond 3 6\nsecond -1 0\nfirst -1 RecursionError\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
