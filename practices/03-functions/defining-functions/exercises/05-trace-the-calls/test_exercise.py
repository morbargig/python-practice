from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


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
    )
