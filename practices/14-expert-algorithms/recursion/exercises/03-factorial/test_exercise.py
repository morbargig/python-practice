from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by factorial"
HINT = "Return n times the factorial of n - 1. The factorial of 0 is 1. Do not print inside factorial."
REVIEW = "Return gives the value back. The recursive call must use a smaller number."


def test_factorial_returns_each_input():
    expect_return(EXERCISE, "factorial", (5,), 120, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "factorial", (1,), 1, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "factorial", (0,), 1, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "factorial", (3,), 6, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_factorial():
    expect_output(
        EXERCISE,
        "5\n",
        "120\n",
        checked="the printed factorial of 5",
        hint="Read n in main. Call factorial. Print the returned value.",
        review="Print writes a line. Return gives the value to the caller.",
    )


def test_printed_zero():
    expect_output(
        EXERCISE,
        "0\n",
        "1\n",
        checked="the printed factorial of 0",
        hint="The factorial of 0 is 1. Print the returned value.",
        review="Check the edge case named on the exercise page.",
    )
