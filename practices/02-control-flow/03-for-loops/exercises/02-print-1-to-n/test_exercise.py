from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_several():
    expect_output(EXERCISE, '4\n', '1\n2\n3\n4\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')

def test_negative():
    expect_output(EXERCISE, '-2\n', '')
