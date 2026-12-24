from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by double"
HINT = "Return number multiplied by 2. Do not print inside double."
REVIEW = "A parameter stores the argument. Return gives the value back."


def test_double_returns_each_input():
    expect_return(EXERCISE, "double", (4,), 8, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "double", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "double", (-3,), -6, checked=CHECKED, hint=HINT, review=REVIEW)


def test_main_prints_the_returned_value():
    expect_return(EXERCISE, "double", (4,), 8, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_output(
        EXERCISE,
        "",
        "8\n",
        checked="the line printed by main",
        hint="main already prints the value returned by double(4).",
        review="Print writes a line. Return gives the value to the caller.",
    )
