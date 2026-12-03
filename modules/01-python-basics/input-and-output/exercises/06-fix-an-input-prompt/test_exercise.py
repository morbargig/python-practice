from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    expect_output(EXERCISE, 'Ada\n', 'Ada\n')

def test_noa():
    expect_output(EXERCISE, 'Noa\n', 'Noa\n')
