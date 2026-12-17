from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '4\n-1\n0\n', 'count 2\nsum 3\nsmallest -1\nlargest 4\n')

def test_empty():
    expect_output(EXERCISE, '0\n', 'count 0\nsum 0\nsmallest none\nlargest none\n')

def test_negatives():
    expect_output(EXERCISE, '-5\n-1\n0\n', 'count 2\nsum -6\nsmallest -5\nlargest -1\n')

def test_one():
    expect_output(EXERCISE, '2\n0\n', 'count 1\nsum 2\nsmallest 2\nlargest 2\n')
