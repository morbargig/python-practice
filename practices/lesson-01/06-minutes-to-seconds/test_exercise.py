from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_two_minutes():
    assert run_program(EXERCISE, '2\n') == '120\n'

def test_zero_minutes():
    assert run_program(EXERCISE, '0\n') == '0\n'

def test_ninety_minutes():
    assert run_program(EXERCISE, '90\n') == '5400\n'
