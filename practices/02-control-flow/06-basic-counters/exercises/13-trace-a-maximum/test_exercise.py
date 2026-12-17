from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_negatives():
    expect_program(
        EXERCISE,
        "",
        "-1\n",
        steps=[("largest", -4), ("largest", -1)],
    )
