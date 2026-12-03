from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_decimal():
    expect_output(EXERCISE, '2.5\n', '3.5\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '1.0\n')

def test_whole():
    expect_output(EXERCISE, '2\n', '3.0\n')
