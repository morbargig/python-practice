from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_two_items():
    assert run_program(EXERCISE, '10\n2\n3\n4\n') == '32\n'

def test_zero_quantity():
    assert run_program(EXERCISE, '5\n0\n4\n1\n') == '4\n'

def test_zero_prices():
    assert run_program(EXERCISE, '0\n3\n0\n8\n') == '0\n'
