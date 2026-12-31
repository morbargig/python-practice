from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four labeled trace lines"
HINT = "Write left, then right, then total, then returned. Use the values from add(2, 5)."
REVIEW = "Trace the parameters and the returned value. Read the Parameters and Return page."


def test_trace_lines():
    expect_output(
        EXERCISE,
        "",
        "left 2\nright 5\ntotal 7\nreturned 7\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
