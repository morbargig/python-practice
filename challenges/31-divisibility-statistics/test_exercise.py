from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    expect_output(EXERCISE, '1\n10\n3\n', 'count 3\nsum 18\n')

def test_zero():
    expect_output(EXERCISE, '0\n0\n5\n', 'count 1\nsum 0\n')

def test_reversed():
    expect_output(EXERCISE, '5\n1\n1\n', 'count 0\nsum 0\n')

def test_negative():
    expect_output(EXERCISE, '-6\n-1\n3\n', 'count 2\nsum -9\n')
