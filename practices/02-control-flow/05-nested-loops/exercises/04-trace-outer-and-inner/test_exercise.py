from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_two_by_two():
    expect_program(
        EXERCISE,
        "",
        "1 1\n1 2\n2 1\n2 2\n",
        steps=[
            ("row", 1),
            ("col", 1),
            ("col", 2),
            ("row", 2),
            ("col", 1),
            ("col", 2),
        ],
    )
