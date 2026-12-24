from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the list after add and after remove"
HINT = "Append the new integer. Print the list. Then pop the last element and print again."
REVIEW = "append and pop change the original list."

def test_add_then_remove():
    expect_output(
        EXERCISE,
        '4\n7\n2\n9\n',
        'after add\n4\n7\n2\n9\nafter remove\n4\n7\n2\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )


def test_same_value():
    expect_output(
        EXERCISE,
        '1\n1\n1\n1\n',
        'after add\n1\n1\n1\n1\nafter remove\n1\n1\n1\n',
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
