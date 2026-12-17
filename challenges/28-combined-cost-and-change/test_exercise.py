from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_cost_20():
    expect_output(EXERCISE, '10\n2\n50\n', 'cost 20\ntens 3\nfives 0\nones 0\n')

def test_exact_payment():
    expect_output(EXERCISE, '7\n1\n7\n', 'cost 7\ntens 0\nfives 0\nones 0\n')

def test_zero_quantity():
    expect_output(EXERCISE, '5\n0\n0\n', 'cost 0\ntens 0\nfives 0\nones 0\n')

def test_change_11():
    expect_output(EXERCISE, '3\n3\n20\n', 'cost 9\ntens 1\nfives 0\nones 1\n')
