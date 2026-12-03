from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '4\n1\n-2\n0\n3\n', '2\n')

def test_none():
    expect_output(EXERCISE, '1\n-5\n', '0\n')

def test_empty():
    expect_output(EXERCISE, '0\n', '0\n')

def test_zeros():
    expect_output(EXERCISE, '3\n5\n0\n0\n', '1\n')
