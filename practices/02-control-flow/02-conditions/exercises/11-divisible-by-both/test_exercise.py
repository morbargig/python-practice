from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_both():
    expect_output(EXERCISE, '2\n3\n12\n', 'Yes\n')

def test_one_only():
    expect_output(EXERCISE, '2\n3\n8\n', 'No\n')

def test_shared():
    expect_output(EXERCISE, '4\n6\n12\n', 'Yes\n')

def test_zero_value():
    expect_output(EXERCISE, '5\n5\n0\n', 'Yes\n')

def test_neither_full():
    expect_output(EXERCISE, '2\n4\n6\n', 'No\n')
