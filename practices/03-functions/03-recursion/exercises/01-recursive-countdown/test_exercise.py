from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent


def test_countdown_from_four():
    expect_output(
        EXERCISE,
        "4\n",
        "4\n3\n2\n1\nDone\n",
        checked="the printed countdown from 4",
        hint="Print n, then call countdown with a smaller number. When n is 0 or less, print Done.",
        review="A recursive call must move toward the base case.",
    )


def test_countdown_from_one():
    expect_output(
        EXERCISE,
        "1\n",
        "1\nDone\n",
        checked="the printed countdown from 1",
        hint="Print 1. The next call receives 0 and prints Done.",
        review="The base case stops the calls.",
    )


def test_countdown_zero_prints_done():
    expect_output(
        EXERCISE,
        "0\n",
        "Done\n",
        checked="the printed countdown from 0",
        hint="When n is 0, print Done.",
        review="Check the edge case named on the exercise page.",
    )


def test_countdown_negative_prints_done():
    expect_output(
        EXERCISE,
        "-2\n",
        "Done\n",
        checked="the printed countdown from a negative number",
        hint="When n is negative, print Done.",
        review="Check the edge case named on the exercise page.",
    )
