from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the shown program"
HINT = "Write the lines print would show. A return does not print by itself."
REVIEW = "Tell print from return. Read the Parameters and Return page."


def test_given_program():
    expect_output(
        EXERCISE,
        "",
        "Start\n5\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
