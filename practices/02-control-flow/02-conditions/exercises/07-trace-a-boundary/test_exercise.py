from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_boundary():
    expect_program(
        EXERCISE,
        "",
        "Pass\n",
        steps=[("score", 60), ("label", "Pass")],
    )
