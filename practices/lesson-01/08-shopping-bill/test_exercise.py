from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_items():
    expect_output(EXERCISE, '10\n2\n3\n4\n', '32\n')

def test_zero_quantity():
    expect_output(EXERCISE, '5\n0\n4\n1\n', '4\n')

def test_zero_prices():
    expect_output(EXERCISE, '0\n3\n0\n8\n', '0\n')
