from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_first_smaller():
    expect_output(EXERCISE, '3\n9\n', '3\n')

def test_second_smaller():
    expect_output(EXERCISE, '9\n3\n', '3\n')

def test_equal():
    expect_output(EXERCISE, '4\n4\n', '4\n')

def test_negatives():
    expect_output(EXERCISE, '-1\n-8\n', '-8\n')

def test_equal_negatives():
    expect_output(EXERCISE, '-5\n-5\n', '-5\n')
