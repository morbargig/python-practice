from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_prints_the_message():
    expect_output(EXERCISE, '', 'Hello, Python\n')

def test_prints_only_that_line():
    expect_output(EXERCISE, '', 'Hello, Python\n')
