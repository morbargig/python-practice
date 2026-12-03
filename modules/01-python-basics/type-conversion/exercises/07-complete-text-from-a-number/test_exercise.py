from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four():
    expect_output(EXERCISE, '4\n', 'count is 4\n')

def test_zero():
    expect_output(EXERCISE, '0\n', 'count is 0\n')
