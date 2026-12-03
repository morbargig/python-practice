from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_low_end():
    expect_output(EXERCISE, '1\n10\n1\n', 'Yes\n')

def test_high_end():
    expect_output(EXERCISE, '1\n10\n10\n', 'Yes\n')

def test_below():
    expect_output(EXERCISE, '1\n10\n0\n', 'No\n')

def test_above():
    expect_output(EXERCISE, '1\n10\n11\n', 'No\n')

def test_same_ends():
    expect_output(EXERCISE, '5\n5\n5\n', 'Yes\n')

def test_reversed_ends():
    expect_output(EXERCISE, '5\n1\n3\n', 'No\n')
