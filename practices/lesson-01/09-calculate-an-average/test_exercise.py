from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_whole_average():
    assert run_program(EXERCISE, '10\n20\n30\n') == '20.00\n'

def test_one_third():
    assert run_program(EXERCISE, '1\n1\n2\n') == '1.33\n'

def test_two():
    assert run_program(EXERCISE, '1\n2\n3\n') == '2.00\n'

def test_negatives_balance():
    assert run_program(EXERCISE, '-3\n0\n3\n') == '0.00\n'
