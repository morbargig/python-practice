from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four call-order trace lines"
HINT = "Start with down(4). Each later call uses a smaller n."
REVIEW = "Call order is the order the calls start."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "call 1 n 4 base no next 3\ncall 2 n 3 base no next 2\ncall 3 n 2 base no next 1\ncall 4 n 1 base yes next none\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
