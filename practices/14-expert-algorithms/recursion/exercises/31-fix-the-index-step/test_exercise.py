from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by total"
HINT = "Move the index toward the length on each recursive call."
REVIEW = "A list walk stops when the index equals the length."


def test_total_returns_each_input():
    expect_return(EXERCISE, "total", ([4, 1, 5], 0), 10, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "total", ([], 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "total", ([7], 0), 7, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_sum():
    expect_output(EXERCISE, "3\n4\n1\n5\n", "10\n", checked="the printed list sum", hint="Read the list in main. Call total. Print the returned value.", review="Print and return stay different.")
