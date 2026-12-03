from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_ada():
    assert run_program(EXERCISE, 'Ada\n') == 'Hello, Ada\n'

def test_noa():
    assert run_program(EXERCISE, 'Noa\n') == 'Hello, Noa\n'

def test_one_letter():
    assert run_program(EXERCISE, 'A\n') == 'Hello, A\n'
