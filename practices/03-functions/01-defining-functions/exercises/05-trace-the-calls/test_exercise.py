from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

CHECKED = "the printed lines A, B, and A, and the name called before each call"
HINT = (
    "Define each function above main, then call it. "
    "A definition does not run the function. Store called before each call."
)
REVIEW = (
    "Defining a function writes the steps. A call runs them. "
    "Read the Defining Functions page and trace the three calls by hand."
)


def test_three_calls():
    expect_program(
        EXERCISE,
        "",
        "A\nB\nA\n",
        steps=[
            ("called", "print_a"),
            ("called", "print_b"),
            ("called", "print_a"),
        ],
        sequence=True,
        checked=CHECKED,
        hint=HINT,
        review=REVIEW,
    )
