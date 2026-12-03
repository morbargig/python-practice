from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    expect_output(EXERCISE, 'Ada\n17\n', 'Ada\n17\nAda\n')

def test_one_letter():
    expect_output(EXERCISE, 'M\n0\n', 'M\n0\nM\n')
