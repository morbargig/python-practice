from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by triple_sum"
HINT = "Add 3 to the result of a smaller call."
REVIEW = "The recursive case must call the same function with a smaller input."


def test_triple_sum_returns_each_input():
    expect_return(EXERCISE, "triple_sum", (4,), 12, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "triple_sum", (1,), 3, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "triple_sum", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_sum():
    expect_output(EXERCISE, "4\n", "12\n", checked="the printed triple sum", hint="main already prints the value returned by triple_sum.", review="Print and return stay different.")
