from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_trace():
    expect_program(
        EXERCISE,
        "",
        "1\n23\n20\n",
        steps=[
            ("total_seconds", 5000),
            ("hours", 1),
            ("left", 1400),
            ("minutes", 23),
            ("seconds", 20),
        ],
    )
