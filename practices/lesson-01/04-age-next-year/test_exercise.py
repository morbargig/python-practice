from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_seventeen():
    expect_output(EXERCISE, '17\n', '18\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '1\n')

def test_sixty_four():
    expect_output(EXERCISE, '64\n', '65\n')
