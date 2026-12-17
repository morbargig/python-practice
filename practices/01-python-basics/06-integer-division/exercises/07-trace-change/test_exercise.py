from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_trace():
    expect_program(
        EXERCISE,
        "",
        "5\n0\n4\n",
        steps=[
            ("price", 46),
            ("payment", 100),
            ("change", 54),
            ("tens", 5),
            ("left", 4),
            ("fives", 0),
            ("ones", 4),
        ],
    )
