from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines from the conditional walk"
HINT = "Follow the branch that matches each value of n."
REVIEW = "A condition can change the next argument."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "even 6\nodd 5\nodd 3\nodd 1\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
