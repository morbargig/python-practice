from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_four_by_six():
    expect_output(EXERCISE, '4\n6\n', '24\n')

def test_seven_by_one():
    expect_output(EXERCISE, '7\n1\n', '7\n')

def test_zero_side():
    expect_output(EXERCISE, '0\n5\n', '0\n')
