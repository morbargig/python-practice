from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_three_four():
    expect_output(EXERCISE, '2\n3\n4\n', '20\n')

def test_zero():
    expect_output(EXERCISE, '0\n5\n2\n', '10\n')

def test_negative():
    expect_output(EXERCISE, '-1\n1\n4\n', '0\n')
