from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by add_even"
HINT = "The recursive call uses n - 2. The stop must match that step."
REVIEW = "The base case must match a step of 2."


def test_add_even_returns_each_input():
    expect_return(EXERCISE, "add_even", (6,), 12, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add_even", (2,), 2, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add_even", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "add_even", (8,), 20, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_sum():
    expect_output(EXERCISE, "6\n", "12\n", checked="the printed even sum", hint="main already prints the value returned by add_even.", review="Print and return stay different.")
