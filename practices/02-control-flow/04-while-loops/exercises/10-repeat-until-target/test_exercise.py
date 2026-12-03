from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_second_guess():
    expect_output(EXERCISE, '5\n1\n5\n', 'No\nYes\n')

def test_immediate():
    expect_output(EXERCISE, '3\n3\n', 'Yes\n')

def test_third_guess():
    expect_output(EXERCISE, '4\n0\n9\n4\n', 'No\nNo\nYes\n')
