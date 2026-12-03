from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_discount():
    expect_output(EXERCISE, '30\n4\n', '108\n')

def test_no_discount():
    expect_output(EXERCISE, '20\n2\n', '40\n')

def test_boundary():
    expect_output(EXERCISE, '10\n10\n', '90\n')

def test_just_below():
    expect_output(EXERCISE, '99\n1\n', '99\n')

def test_zero_quantity():
    expect_output(EXERCISE, '25\n0\n', '0\n')

def test_price_100():
    expect_output(EXERCISE, '100\n1\n', '90\n')
