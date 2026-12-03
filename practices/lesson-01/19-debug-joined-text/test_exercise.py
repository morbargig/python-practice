from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_shown_case():
    expect_output(EXERCISE, '8\n3\n', '11\n')

def test_other_values():
    expect_output(EXERCISE, '4\n7\n', '11\n')

def test_zero():
    expect_output(EXERCISE, '0\n0\n', '0\n')

def test_negative():
    expect_output(EXERCISE, '-2\n2\n', '0\n')
