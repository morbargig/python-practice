from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by add"
HINT = "total already holds the sum. Return that value."
REVIEW = "Return gives a value back. Print is a different step."


def test_add_returns_each_input():
    expect_return(EXERCISE, "add", (4, 1), 5, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add", (0, 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add", (2, -2), 0, checked=CHECKED, hint=HINT, review=REVIEW)


def test_main_prints_the_returned_value():
    expect_return(EXERCISE, "add", (4, 1), 5, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_output(
        EXERCISE,
        "",
        "5\n",
        checked="the line printed by main",
        hint="main already prints the value returned by add(4, 1).",
        review="The missing line gives total back to the caller.",
    )
