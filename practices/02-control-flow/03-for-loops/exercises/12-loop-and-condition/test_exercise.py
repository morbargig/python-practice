from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_some():
    expect_output(EXERCISE, '5\n3\n', '4\n5\n')

def test_none():
    expect_output(EXERCISE, '5\n5\n', '')

def test_above_zero():
    expect_output(EXERCISE, '3\n0\n', '1\n2\n3\n')

def test_negative_limit():
    expect_output(EXERCISE, '4\n-2\n', '1\n2\n3\n4\n')

def test_empty_range():
    expect_output(EXERCISE, '0\n-5\n', '')
