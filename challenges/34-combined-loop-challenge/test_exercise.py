from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '2\n3\n-4\n0\n', 'count 3\neven 2\nsum 1\nlargest 3\n')

def test_empty():
    expect_output(EXERCISE, '0\n', 'count 0\neven 0\nsum 0\nlargest none\n')

def test_negatives():
    expect_output(EXERCISE, '-5\n-1\n0\n', 'count 2\neven 0\nsum -6\nlargest -1\n')

def test_negative_even():
    expect_output(EXERCISE, '-2\n0\n', 'count 1\neven 1\nsum -2\nlargest -2\n')
