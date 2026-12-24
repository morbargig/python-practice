from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_four_lines():
    expect_program(
        EXERCISE,
        '',
        '17\n3.5\nAda\nTrue\n',
        steps=[("whole", 17), ("price", 3.5), ("name", "Ada"), ("ready", True)],
    )
