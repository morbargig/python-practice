from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_trace_17():
    expect_program(
        EXERCISE,
        "",
        "18\n",
        steps=[("age", 17), ("next_age", 18)],
    )
