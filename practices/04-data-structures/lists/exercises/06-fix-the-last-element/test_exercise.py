from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the last element"
HINT = "Use the last index. The last index is len(numbers) - 1."
REVIEW = "len(numbers) is not an index in the list."

def test_last():
    expect_output(
        EXERCISE,
        '4\n7\n2\n',
        '2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_other():
    expect_output(
        EXERCISE,
        '8\n1\n6\n',
        '6\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_same():
    expect_output(
        EXERCISE,
        '3\n3\n3\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
