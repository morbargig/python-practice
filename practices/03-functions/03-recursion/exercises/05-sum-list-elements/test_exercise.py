from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by sum_list"
HINT = "Stop when index equals the length. Otherwise add values[index] to the sum from the next index. Do not print inside sum_list."
REVIEW = "A recursive list walk needs a base case when the index reaches the length."


def test_sum_list_returns_each_input():
    expect_return(
        EXERCISE,
        "sum_list",
        ([4, 7, 2],),
        13,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "sum_list",
        ([-2, 5],),
        3,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "sum_list",
        ([],),
        0,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_printed_sum():
    expect_output(
        EXERCISE,
        "3\n4\n7\n2\n",
        "13\n",
        checked="the printed list sum",
        hint="Read the list in main. Call sum_list. Print the returned value.",
        review="Print writes a line. Return gives the value to the caller.",
    )


def test_printed_empty():
    expect_output(
        EXERCISE,
        "0\n",
        "0\n",
        checked="the printed list sum for an empty list",
        hint="An empty list still has a sum. Print the returned 0.",
        review="Check the edge case named on the exercise page.",
    )
