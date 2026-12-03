from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_equal():
    expect_output(EXERCISE, '5\n5\n', 'True\n')

def test_smaller():
    expect_output(EXERCISE, '4\n6\n', 'False\n')

def test_greater():
    expect_output(EXERCISE, '7\n2\n', 'True\n')

def test_negative_equal():
    expect_output(EXERCISE, '-1\n-1\n', 'True\n')
