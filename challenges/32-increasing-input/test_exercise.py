from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_yes():
    expect_output(EXERCISE, '3\n1\n2\n3\n', 'Yes\n')

def test_no():
    expect_output(EXERCISE, '3\n1\n3\n2\n', 'No\n')

def test_one():
    expect_output(EXERCISE, '1\n5\n', 'Yes\n')

def test_equal():
    expect_output(EXERCISE, '2\n2\n2\n', 'No\n')

def test_negatives():
    expect_output(EXERCISE, '3\n-2\n-1\n0\n', 'Yes\n')

def test_down():
    expect_output(EXERCISE, '2\n0\n-1\n', 'No\n')
