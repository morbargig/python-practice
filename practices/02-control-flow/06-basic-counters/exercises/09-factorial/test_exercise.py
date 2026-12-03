from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    expect_output(EXERCISE, '0\n', '1\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_four():
    expect_output(EXERCISE, '4\n', '24\n')

def test_five():
    expect_output(EXERCISE, '5\n', '120\n')

def test_six():
    expect_output(EXERCISE, '6\n', '720\n')
