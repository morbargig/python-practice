from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by count_target"
HINT = "Walk the list. Return how many elements equal the target. Do not print inside count_target."
REVIEW = "A list can be an argument. Return gives the count back."


def test_count_target_returns_each_input():
    expect_return(
        EXERCISE,
        "count_target",
        ([4, 7, 4, 2, 4], 4),
        3,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "count_target",
        ([1, 2, 3], 9),
        0,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
    expect_return(
        EXERCISE,
        "count_target",
        ([], 5),
        0,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_printed_count():
    expect_output(
        EXERCISE,
        "5\n4\n7\n4\n2\n4\n4\n",
        "3\n",
        checked="the printed count",
        hint="Read the list and the target in main. Call count_target. Print the returned value.",
        review="Print writes a line. Return gives the value to the caller.",
    )


def test_printed_empty():
    expect_output(
        EXERCISE,
        "0\n5\n",
        "0\n",
        checked="the printed count for an empty list",
        hint="An empty list still has a count. Print the returned 0.",
        review="Check the edge case named on the exercise page.",
    )
