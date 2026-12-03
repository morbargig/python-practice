from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    expect_output(EXERCISE, 'Ada\n17\n', 'Hello, Ada\nNext year: 18\n')

def test_zero_age():
    expect_output(EXERCISE, 'Noa\n0\n', 'Hello, Noa\nNext year: 1\n')

def test_one_letter():
    expect_output(EXERCISE, 'A\n64\n', 'Hello, A\nNext year: 65\n')
