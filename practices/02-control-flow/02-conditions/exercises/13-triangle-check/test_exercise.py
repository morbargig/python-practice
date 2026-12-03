from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_valid():
    expect_output(EXERCISE, '3\n4\n5\n', 'Yes\n')

def test_equal_sides():
    expect_output(EXERCISE, '1\n1\n1\n', 'Yes\n')

def test_flat():
    expect_output(EXERCISE, '1\n2\n3\n', 'No\n')

def test_too_long():
    expect_output(EXERCISE, '5\n1\n1\n', 'No\n')

def test_zero():
    expect_output(EXERCISE, '0\n1\n1\n', 'No\n')

def test_negative():
    expect_output(EXERCISE, '-1\n4\n4\n', 'No\n')
