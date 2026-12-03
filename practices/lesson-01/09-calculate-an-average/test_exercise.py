from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_whole_average():
    expect_output(EXERCISE, '10\n20\n30\n', '20.00\n')

def test_one_third():
    expect_output(EXERCISE, '1\n1\n2\n', '1.33\n')

def test_two():
    expect_output(EXERCISE, '1\n2\n3\n', '2.00\n')

def test_equal_values():
    expect_output(EXERCISE, '5\n5\n5\n', '5.00\n')

def test_all_negative():
    expect_output(EXERCISE, '-1\n-1\n-1\n', '-1.00\n')

def test_negatives_balance():
    expect_output(EXERCISE, '-3\n0\n3\n', '0.00\n')

def test_rounding():
    expect_output(EXERCISE, '2\n2\n3\n', '2.33\n')
