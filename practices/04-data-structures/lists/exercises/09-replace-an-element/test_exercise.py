from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the three elements after the change"
HINT = "Write the new value into the original list at the given index."
REVIEW = "Changing the original list is not the same as creating a new list."

def test_middle():
    expect_output(
        EXERCISE,
        '4\n7\n2\n1\n9\n',
        '4\n9\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_first():
    expect_output(
        EXERCISE,
        '4\n7\n2\n0\n5\n',
        '5\n7\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_last():
    expect_output(
        EXERCISE,
        '4\n7\n2\n2\n8\n',
        '4\n7\n8\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
