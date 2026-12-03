from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_ten_by_three():
    expect_output(EXERCISE, '10\n3\n', '30\n')

def test_zero_quantity():
    expect_output(EXERCISE, '5\n0\n', '0\n')

def test_zero_price():
    expect_output(EXERCISE, '0\n4\n', '0\n')
