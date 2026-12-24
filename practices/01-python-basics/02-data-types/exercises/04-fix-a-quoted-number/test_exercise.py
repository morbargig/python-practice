from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_prints_four():
    expect_program(EXERCISE, '', '4\n', steps=[("count", 3)])
