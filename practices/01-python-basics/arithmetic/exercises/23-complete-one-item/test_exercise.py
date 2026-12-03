from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_six_by_four():
    expect_output(EXERCISE, '6\n4\n', '24\n')

def test_zero_quantity():
    expect_output(EXERCISE, '8\n0\n', '0\n')

def test_zero_price():
    expect_output(EXERCISE, '0\n9\n', '0\n')
