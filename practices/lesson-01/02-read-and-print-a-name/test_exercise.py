from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    expect_output(EXERCISE, 'Ada\n', 'Hello, Ada\n')

def test_noa():
    expect_output(EXERCISE, 'Noa\n', 'Hello, Noa\n')

def test_one_letter():
    expect_output(EXERCISE, 'A\n', 'Hello, A\n')
