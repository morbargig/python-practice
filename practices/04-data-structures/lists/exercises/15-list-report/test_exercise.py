from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the six report lines"
HINT = "Print length, first element, last element, count of the target, sum of even values, then count above the average."
REVIEW = "Greater than is not greater than or equal to. The last index is len(numbers) - 1."

def test_mixed():
    expect_output(
        EXERCISE,
        '5\n4\n7\n2\n3\n8\n4\n',
        '5\n4\n8\n1\n14\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_one():
    expect_output(
        EXERCISE,
        '1\n6\n6\n',
        '1\n6\n6\n1\n6\n0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_none_above():
    expect_output(
        EXERCISE,
        '3\n2\n2\n2\n9\n',
        '3\n2\n2\n0\n6\n0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
