from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the two functions"
HINT = "Write each print when that line runs. A back line waits."
REVIEW = "Two functions can share the call stack."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "first 3\nsecond 2\nfirst 1\nsecond 0\nback 1\nback 3\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
