from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_several():
    expect_output(EXERCISE, '3\n12\n', '3\n6\n9\n12\n')

def test_inside():
    expect_output(EXERCISE, '3\n10\n', '3\n6\n9\n')

def test_equal():
    expect_output(EXERCISE, '5\n5\n', '5\n')

def test_none():
    expect_output(EXERCISE, '4\n3\n', '')
