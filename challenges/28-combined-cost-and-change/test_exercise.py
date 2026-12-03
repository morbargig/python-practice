from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_cost_20():
    expect_output(EXERCISE, '10\n2\n50\n', '20\n3\n0\n0\n')

def test_exact_payment():
    expect_output(EXERCISE, '7\n1\n7\n', '7\n0\n0\n0\n')

def test_zero_quantity():
    expect_output(EXERCISE, '5\n0\n0\n', '0\n0\n0\n0\n')

def test_change_11():
    expect_output(EXERCISE, '3\n3\n20\n', '9\n1\n0\n1\n')
