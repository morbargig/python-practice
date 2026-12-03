from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    assert run_program(EXERCISE, '0\n') == '0 0 0\n'

def test_example():
    assert run_program(EXERCISE, '3723\n') == '1 2 3\n'

def test_under_one_minute():
    assert run_program(EXERCISE, '59\n') == '0 0 59\n'

def test_exact_hour():
    assert run_program(EXERCISE, '3600\n') == '1 0 0\n'
