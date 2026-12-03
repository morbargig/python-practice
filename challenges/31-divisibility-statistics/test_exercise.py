from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    expect_output(EXERCISE, '1\n10\n3\n', '3\n18\n')

def test_zero():
    expect_output(EXERCISE, '0\n0\n5\n', '1\n0\n')

def test_reversed():
    expect_output(EXERCISE, '5\n1\n1\n', '0\n0\n')

def test_negative():
    expect_output(EXERCISE, '-6\n-1\n3\n', '2\n-9\n')
