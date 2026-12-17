from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '3\n-2\n5\n5\n', 'sum 8\naverage 2.67\nsmallest -2\nlargest 5\n')

def test_one():
    expect_output(EXERCISE, '1\n4\n', 'sum 4\naverage 4.00\nsmallest 4\nlargest 4\n')

def test_tie_negative():
    expect_output(EXERCISE, '2\n-3\n-3\n', 'sum -6\naverage -3.00\nsmallest -3\nlargest -3\n')
