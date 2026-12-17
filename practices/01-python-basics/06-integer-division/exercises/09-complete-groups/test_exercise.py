from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_17_and_5():
    expect_output(EXERCISE, '17\n5\n', 'groups 3\nleftover 2\n')

def test_zero_total():
    expect_output(EXERCISE, '0\n5\n', 'groups 0\nleftover 0\n')

def test_100_and_60():
    expect_output(EXERCISE, '100\n60\n', 'groups 1\nleftover 40\n')
