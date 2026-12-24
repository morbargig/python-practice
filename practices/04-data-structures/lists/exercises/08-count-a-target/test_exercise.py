from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "how many times the target appears"
HINT = "Walk the list. Add 1 when an element equals the target."
REVIEW = "A counter starts at 0 before the loop. Equal uses ==."

def test_three_matches():
    expect_output(
        EXERCISE,
        '5\n4\n7\n4\n2\n4\n4\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_missing():
    expect_output(
        EXERCISE,
        '3\n1\n2\n3\n9\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_empty():
    expect_output(
        EXERCISE,
        '0\n5\n',
        '0\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_all_match():
    expect_output(
        EXERCISE,
        '3\n8\n8\n8\n8\n',
        '3\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
