from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by count_items"
HINT = "Stop when index equals the length. Otherwise count 1 plus the count from the next index. Do not print inside count_items."
REVIEW = "A recursive list walk needs a base case when the index reaches the length."


def test_count_items_returns_each_input():
    expect_return(
        EXERCISE,
        "count_items",
        ([5, 1, 8],),
        3,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "count_items",
        ([9],),
        1,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "count_items",
        ([],),
        0,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_printed_count():
    expect_output(
        EXERCISE,
        "3\n5\n1\n8\n",
        "3\n",
        checked="the printed item count",
        hint="Read the list in main. Call count_items. Print the returned value.",
        review="Print writes a line. Return gives the value to the caller.",
    )


def test_printed_empty():
    expect_output(
        EXERCISE,
        "0\n",
        "0\n",
        checked="the printed item count for an empty list",
        hint="An empty list still has a count. Print the returned 0.",
        review="Check the edge case named on the exercise page.",
    )
