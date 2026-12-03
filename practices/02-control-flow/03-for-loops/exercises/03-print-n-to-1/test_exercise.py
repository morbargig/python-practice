from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_several():
    expect_output(EXERCISE, '4\n', '4\n3\n2\n1\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')

def test_three():
    expect_output(EXERCISE, '3\n', '3\n2\n1\n')
