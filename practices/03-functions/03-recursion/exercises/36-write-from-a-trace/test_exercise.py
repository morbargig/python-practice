from pathlib import Path

from tests.support import expect_output, expect_return

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the value returned by keep_large_digits"
HINT = "Keep a digit only when the trace keeps it. Then use the same rule on the remaining number."
REVIEW = "Greater than does not include equal."


def test_keep_large_digits_returns_each_input():
    expect_return(EXERCISE, "keep_large_digits", (582,), 8, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "keep_large_digits", (975,), 16, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "keep_large_digits", (123,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "keep_large_digits", (0,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "keep_large_digits", (5,), 0, checked=CHECKED, hint=HINT, review=REVIEW)
    expect_return(EXERCISE, "keep_large_digits", (6,), 6, checked=CHECKED, hint=HINT, review=REVIEW)


def test_printed_value():
    expect_output(EXERCISE, "582\n", "8\n", checked="the printed kept-digit sum", hint="Read n in main. Call keep_large_digits. Print the returned value.", review="Print and return stay different.")
