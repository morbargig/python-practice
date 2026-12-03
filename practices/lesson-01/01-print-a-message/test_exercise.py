from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_prints_the_message():
    assert run_program(EXERCISE, '') == 'Hello, Python\n'

def test_prints_only_that_line():
    assert run_program(EXERCISE, '') == 'Hello, Python\n'
