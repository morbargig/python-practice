from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ten_minus_three():
    expect_output(EXERCISE, '10\n3\n', '7\n')

def test_zero():
    expect_output(EXERCISE, '0\n0\n', '0\n')

def test_smaller_first():
    expect_output(EXERCISE, '3\n10\n', '-7\n')

def test_negatives():
    expect_output(EXERCISE, '-2\n-5\n', '3\n')
