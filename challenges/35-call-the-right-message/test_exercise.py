from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_answers():
    expect_output(EXERCISE, '2\n4\n-3\n', 'Start\nYes\nNo\n')

def test_none():
    expect_output(EXERCISE, '0\n', 'Start\n')

def test_zero_answer():
    expect_output(EXERCISE, '1\n0\n', 'Start\nNo\n')

def test_three_answers():
    expect_output(EXERCISE, '3\n1\n2\n-4\n', 'Start\nYes\nYes\nNo\n')
