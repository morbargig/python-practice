from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the six return-order lines for the two functions"
HINT = "Follow take(5) down to skip(0). Then write each return."
REVIEW = "A helper can skip a value that the other function keeps."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "return 1 function skip n 0 base yes returned 0\nreturn 2 function take n 1 base no returned 1\nreturn 3 function skip n 2 base no returned 1\nreturn 4 function take n 3 base no returned 4\nreturn 5 function skip n 4 base no returned 4\nreturn 6 function take n 5 base no returned 9\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
