from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    expect_program(EXERCISE, 'Ada\n17\n', 'Ada\n17\nAda\n', names={"name": "Ada", "age": "17"})

def test_one_letter():
    expect_program(EXERCISE, 'M\n0\n', 'M\n0\nM\n', names={"name": "M", "age": "0"})
