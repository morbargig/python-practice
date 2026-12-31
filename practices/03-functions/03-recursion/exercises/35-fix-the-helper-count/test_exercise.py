from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by start"
HINT = "Count an element only when it is less than 0. Then walk the next index."
REVIEW = "Less than does not include equal. 0 is not negative."


def test_start_returns_each_input():
    expect_return(EXERCISE, "start", ([3, -1, 0],), 1, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "start", ([],), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "start", ([1, 2],), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "start", ([-1, -2],), 2, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "start", ([0],), 0, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_count():
    expect_output(EXERCISE, "3\n3\n-1\n0\n", "1\n", checked="the printed negative count", hint="main already prints the value returned by start.", review="Print and return stay different.")
