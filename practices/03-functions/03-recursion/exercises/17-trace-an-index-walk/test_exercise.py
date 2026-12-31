from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the five return-order index-walk lines"
HINT = "Start from the call whose index equals the length. Then walk back toward index 0."
REVIEW = "Greater than does not include equal. An empty rest of the list returns 0."


def test_printed_answer():
    expect_output(
        EXERCISE,
        "",
        "return 1 index 4 element none base yes returned 0\nreturn 2 index 3 element 5 base no returned 1\nreturn 3 index 2 element 0 base no returned 1\nreturn 4 index 1 element -1 base no returned 1\nreturn 5 index 0 element 3 base no returned 2\n",
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
