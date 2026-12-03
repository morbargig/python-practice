from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_decimal():
    expect_output(EXERCISE, '2.5\n', '2.5\n')

def test_half():
    expect_output(EXERCISE, '0.5\n', '0.5\n')

def test_whole():
    expect_output(EXERCISE, '3\n', '3.0\n')
