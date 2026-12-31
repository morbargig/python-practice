from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the four return-order trace lines"
HINT = "Write the base-case return first. Then add 2 on each later return."
REVIEW = "Return order is the reverse of call order for this function."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "return 1 n 0 returned 0\nreturn 2 n 1 returned 2\nreturn 3 n 2 returned 4\nreturn 4 n 3 returned 6\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
