from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_middle():
    expect_output(EXERCISE, '3\n9\n4\n', '9\n')

def test_first():
    expect_output(EXERCISE, '9\n3\n4\n', '9\n')

def test_last():
    expect_output(EXERCISE, '1\n2\n8\n', '8\n')

def test_all_equal():
    expect_output(EXERCISE, '5\n5\n5\n', '5\n')

def test_negatives():
    expect_output(EXERCISE, '-1\n-5\n-3\n', '-1\n')

def test_tie():
    expect_output(EXERCISE, '2\n2\n1\n', '2\n')
