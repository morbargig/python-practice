from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_17_and_5():
    expect_output(EXERCISE, '17\n5\n', '3\n2\n')

def test_zero_total():
    expect_output(EXERCISE, '0\n5\n', '0\n0\n')

def test_100_and_60():
    expect_output(EXERCISE, '100\n60\n', '1\n40\n')
