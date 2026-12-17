from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_trace():
    expect_program(
        EXERCISE,
        "",
        "24\n",
        steps=[("price", 8), ("count", 3), ("cost", 24)],
    )
