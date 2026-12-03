from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_by_three():
    expect_output(EXERCISE, '2\n3\n', '***\n***\n')

def test_one():
    expect_output(EXERCISE, '1\n1\n', '*\n')

def test_zero_rows():
    expect_output(EXERCISE, '0\n4\n', '')

def test_zero_cols():
    expect_output(EXERCISE, '3\n0\n', '')

def test_one_row():
    expect_output(EXERCISE, '1\n5\n', '*****\n')
