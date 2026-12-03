from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_equal():
    expect_output(EXERCISE, '4\n4\n', 'True\n')

def test_different():
    expect_output(EXERCISE, '4\n5\n', 'False\n')

def test_negative_pair():
    expect_output(EXERCISE, '-2\n-2\n', 'True\n')

def test_zeros():
    expect_output(EXERCISE, '0\n0\n', 'True\n')
