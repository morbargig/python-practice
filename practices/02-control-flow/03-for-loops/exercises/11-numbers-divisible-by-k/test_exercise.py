from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_some():
    expect_output(EXERCISE, '10\n3\n', '3\n6\n9\n')

def test_none():
    expect_output(EXERCISE, '3\n5\n', '')

def test_same():
    expect_output(EXERCISE, '5\n5\n', '5\n')

def test_every():
    expect_output(EXERCISE, '4\n1\n', '1\n2\n3\n4\n')

def test_empty():
    expect_output(EXERCISE, '0\n2\n', '')
