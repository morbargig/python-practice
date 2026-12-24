from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_eighty_three():
    expect_output(EXERCISE, '83\n', '3\n')

def test_ten():
    expect_output(EXERCISE, '10\n', '0\n')

def test_seven():
    expect_output(EXERCISE, '7\n', '7\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '0\n')

def test_three_digits():
    expect_output(EXERCISE, '105\n', '5\n')
