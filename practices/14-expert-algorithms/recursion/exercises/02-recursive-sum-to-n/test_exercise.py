from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by sum_to_n"
HINT = "Return n plus the sum of the numbers below n. Stop at 0. Do not print inside sum_to_n."
REVIEW = "Return gives the value back. The recursive call must use a smaller number."


def test_sum_to_n_returns_each_input():
    expect_return(EXERCISE, "sum_to_n", (3,), 6, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "sum_to_n", (1,), 1, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "sum_to_n", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "sum_to_n", (5,), 15, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_sum():
    expect_output(
        EXERCISE,
        "3\n",
        "6\n",
        checked="the printed sum from 1 to 3",
        hint="Read n in main. Call sum_to_n. Print the returned value.",
        review="Print writes a line. Return gives the value to the caller.",
    )


def test_printed_zero():
    expect_output(
        EXERCISE,
        "0\n",
        "0\n",
        checked="the printed sum for 0",
        hint="The sum to 0 is 0. Print the returned value.",
        review="Check the edge case named on the exercise page.",
    )
