from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed countdown from the corrected function"
HINT = "Trace the shown function by hand. Then compare it with the intended output."
REVIEW = "A recursive function needs a call that does not call itself again."


def test_from_three():
    expect_output(EXERCISE, "3\n", "3\n2\n1\n", checked=CHECKED, hint=HINT, review=REVIEW)


def test_from_one():
    expect_output(EXERCISE, "1\n", "1\n", checked=CHECKED, hint=HINT, review=REVIEW)


def test_zero_prints_nothing():
    expect_output(EXERCISE, "0\n", "", checked="the printed result for 0", hint=HINT, review=REVIEW)
