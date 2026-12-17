from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_seventeen():
    expect_program(EXERCISE, '17\n', '18\n', names={"age": 17})

def test_zero():
    expect_program(EXERCISE, '0\n', '1\n', names={"age": 0})

def test_sixty_four():
    expect_program(EXERCISE, '64\n', '65\n', names={"age": 64})
