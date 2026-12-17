from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent


def test_equal_six():
    expect_program(
        EXERCISE,
        "",
        "False\nTrue\n",
        steps=[
            ("left", 6),
            ("right", 6),
            ("is_greater", False),
            ("is_equal", True),
        ],
    )
