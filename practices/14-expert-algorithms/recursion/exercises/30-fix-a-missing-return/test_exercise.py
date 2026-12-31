from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by add_to"
HINT = "Give the computed sum back to the caller."
REVIEW = "A line that computes a value does not return that value by itself."


def test_add_to_returns_each_input():
    expect_return(EXERCISE, "add_to", (3,), 6, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add_to", (1,), 1, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add_to", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_sum():
    expect_output(EXERCISE, "3\n", "6\n", checked="the printed sum", hint="Call add_to in main and print the returned value.", review="Print and return stay different.")
