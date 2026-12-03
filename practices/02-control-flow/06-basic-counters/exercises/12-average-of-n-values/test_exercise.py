from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_whole():
    expect_output(EXERCISE, '3\n4\n5\n6\n', '5.00\n')

def test_one():
    expect_output(EXERCISE, '1\n2\n', '2.00\n')

def test_cancel():
    expect_output(EXERCISE, '2\n-1\n1\n', '0.00\n')

def test_rounding():
    expect_output(EXERCISE, '3\n1\n1\n2\n', '1.33\n')

def test_half():
    expect_output(EXERCISE, '2\n1\n2\n', '1.50\n')
