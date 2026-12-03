from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_greater():
    expect_output(EXERCISE, '8\n3\n', 'True\n')

def test_smaller():
    expect_output(EXERCISE, '3\n8\n', 'False\n')

def test_equal():
    expect_output(EXERCISE, '5\n5\n', 'False\n')

def test_negatives():
    expect_output(EXERCISE, '-1\n-4\n', 'True\n')
