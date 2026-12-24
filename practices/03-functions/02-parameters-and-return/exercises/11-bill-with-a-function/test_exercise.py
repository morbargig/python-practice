from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by bill"
HINT = "Return price multiplied by quantity. Do not print inside bill."
REVIEW = "main reads the input, calls bill, and prints the returned value."


def test_bill_returns_each_input():
    expect_return(EXERCISE, "bill", (4, 3), 12, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "bill", (5, 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "bill", (7, 1), 7, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_bill():
    expect_output(
        EXERCISE,
        "4\n3\n",
        "12\n",
        checked="the printed bill for price 4 and quantity 3",
        hint="Read the price, then the quantity. Print the value returned by bill.",
        review="The first input line is the price. The second input line is the quantity.",
    )


def test_printed_zero_quantity():
    expect_output(
        EXERCISE,
        "5\n0\n",
        "0\n",
        checked="the printed bill for quantity 0",
        hint="A quantity of 0 is allowed. Print the returned bill.",
        review="Check the edge case named on the exercise page.",
    )


def test_printed_one_item():
    expect_output(
        EXERCISE,
        "7\n1\n",
        "7\n",
        checked="the printed bill for one item",
        hint="One item still uses price multiplied by quantity.",
        review="Call bill with the two converted values.",
    )
