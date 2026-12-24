from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_by_four():
    expect_output(EXERCISE, '2\n4\n', '****\n****\n')

def test_zero_rows():
    expect_output(EXERCISE, '0\n3\n', '')

def test_one_by_two():
    expect_output(EXERCISE, '1\n2\n', '**\n')

def test_zero_columns():
    expect_output(EXERCISE, '2\n0\n', '')
