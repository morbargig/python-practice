from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_divisible_by_400():
    expect_output(EXERCISE, '2000\n', 'Yes\n')

def test_century():
    expect_output(EXERCISE, '1900\n', 'No\n')

def test_leap():
    expect_output(EXERCISE, '2024\n', 'Yes\n')

def test_common():
    expect_output(EXERCISE, '2023\n', 'No\n')

def test_1600():
    expect_output(EXERCISE, '1600\n', 'Yes\n')

def test_2100():
    expect_output(EXERCISE, '2100\n', 'No\n')
