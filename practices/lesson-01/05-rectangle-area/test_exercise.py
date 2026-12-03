from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_four_by_six():
    assert run_program(EXERCISE, '4\n6\n') == '24\n'

def test_seven_by_one():
    assert run_program(EXERCISE, '7\n1\n') == '7\n'

def test_zero_side():
    assert run_program(EXERCISE, '0\n5\n') == '0\n'
