from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by count_zeros"
HINT = "Trace the shown function on the listed input. Then compare it with the intended count."
REVIEW = "A value is not an index."


def test_count_zeros_returns_each_input():
    expect_return(EXERCISE, "count_zeros", ([0, 4, 0, 1, 5], 0), 2, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "count_zeros", ([], 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "count_zeros", ([1, 2], 0), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "count_zeros", ([0, 0, 0], 0), 3, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_count():
    expect_output(EXERCISE, "5\n0\n4\n0\n1\n5\n", "2\n", checked="the printed zero count", hint="Read the list in main. Call count_zeros. Print the returned value.", review="Print and return stay different.")
