from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_up_to_three():
    expect_program(
        EXERCISE,
        "",
        "1\n2\n3\n",
        steps=[("number", 1), ("number", 2), ("number", 3), ("number", 4)],
    )
