from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by add"
HINT = "add should return the sum. A print inside add does not return that sum."
REVIEW = "Tell print from return. Read the Parameters and Return page."


def test_add_returns_each_input():
    expect_return(EXERCISE, "add", (2, 3), 5, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add", (0, 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add", (-4, 1), -3, checked=CHECKED, hint=HINT, review=REVIEW)


def test_main_prints_one_returned_line():
    expect_return(EXERCISE, "add", (2, 3), 5, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_output(
        EXERCISE,
        "",
        "5\n",
        checked="the line printed by main",
        hint="main prints result. add should not print a second line.",
        review="Print writes a line. Return gives the value to the caller.",
    )
