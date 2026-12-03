from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_seven():
    expect_output(EXERCISE, '7\n', '1\n3\n5\n7\n')

def test_one():
    expect_output(EXERCISE, '1\n', '1\n')

def test_two():
    expect_output(EXERCISE, '2\n', '1\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '')

def test_eight():
    expect_output(EXERCISE, '8\n', '1\n3\n5\n7\n')
