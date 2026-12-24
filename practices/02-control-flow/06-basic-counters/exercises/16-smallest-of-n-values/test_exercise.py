from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '3\n-2\n5\n5\n', '-2\n')

def test_one():
    expect_output(EXERCISE, '1\n4\n', '4\n')

def test_all_negative():
    expect_output(EXERCISE, '3\n-8\n-1\n-3\n', '-8\n')

def test_later_smallest():
    expect_output(EXERCISE, '3\n5\n-2\n1\n', '-2\n')

def test_tie():
    expect_output(EXERCISE, '2\n7\n7\n', '7\n')
