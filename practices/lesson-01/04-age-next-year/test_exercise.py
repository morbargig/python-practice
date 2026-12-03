from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_seventeen():
    assert run_program(EXERCISE, '17\n') == '18\n'

def test_zero():
    assert run_program(EXERCISE, '0\n') == '1\n'

def test_sixty_four():
    assert run_program(EXERCISE, '64\n') == '65\n'
