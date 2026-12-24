from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_by_three():
    expect_output(EXERCISE, '2\n3\n', '1 1\n1 2\n1 3\n2 1\n2 2\n2 3\n')

def test_one():
    expect_output(EXERCISE, '1\n1\n', '1 1\n')

def test_zero_rows():
    expect_output(EXERCISE, '0\n3\n', '')

def test_three_by_one():
    expect_output(EXERCISE, '3\n1\n', '1 1\n2 1\n3 1\n')

def test_zero_columns():
    expect_output(EXERCISE, '3\n0\n', '')
