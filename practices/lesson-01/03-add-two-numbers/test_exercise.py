from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_positive():
    assert run_program(EXERCISE, '8\n3\n') == '11\n'

def test_negative_and_positive():
    assert run_program(EXERCISE, '-2\n5\n') == '3\n'

def test_zeros():
    assert run_program(EXERCISE, '0\n0\n') == '0\n'

def test_two_negatives():
    assert run_program(EXERCISE, '-4\n-6\n') == '-10\n'
