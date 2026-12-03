from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_mixed():
    expect_output(EXERCISE, '3\n-2\n5\n5\n', '8\n2.67\n-2\n5\n')

def test_one():
    expect_output(EXERCISE, '1\n4\n', '4\n4.00\n4\n4\n')

def test_tie_negative():
    expect_output(EXERCISE, '2\n-3\n-3\n', '-6\n-3.00\n-3\n-3\n')
