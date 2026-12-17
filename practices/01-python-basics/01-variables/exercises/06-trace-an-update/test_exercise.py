from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_trace_10():
    expect_program(
        EXERCISE,
        "",
        "15\n",
        steps=[("score", 10), ("score", 15)],
    )
