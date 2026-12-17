from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_sum_to_three():
    expect_program(
        EXERCISE,
        "",
        "6\n",
        steps=[("total", 0), ("total", 1), ("total", 3), ("total", 6)],
    )
