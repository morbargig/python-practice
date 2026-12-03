from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_two_values():
    expect_output(EXERCISE, '4\n-1\n0\n', '4\n-1\n')

def test_immediate():
    expect_output(EXERCISE, '0\n', '')

def test_stop_early():
    expect_output(EXERCISE, '2\n0\n9\n', '2\n')
