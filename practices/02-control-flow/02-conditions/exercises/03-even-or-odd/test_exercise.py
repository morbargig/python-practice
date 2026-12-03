from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_even():
    expect_output(EXERCISE, '4\n', 'Even\n')

def test_odd():
    expect_output(EXERCISE, '7\n', 'Odd\n')

def test_zero():
    expect_output(EXERCISE, '0\n', 'Even\n')

def test_negative_even():
    expect_output(EXERCISE, '-2\n', 'Even\n')

def test_negative_odd():
    expect_output(EXERCISE, '-3\n', 'Odd\n')
