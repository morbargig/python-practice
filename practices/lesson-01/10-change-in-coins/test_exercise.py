from pathlib import Path

from tests.support import run_program

EXERCISE = Path(__file__).resolve().parent

def test_change_26():
    assert run_program(EXERCISE, '24\n50\n') == '2\n1\n1\n'

def test_no_change():
    assert run_program(EXERCISE, '30\n30\n') == '0\n0\n0\n'

def test_change_4():
    assert run_program(EXERCISE, '0\n4\n') == '0\n0\n4\n'

def test_change_19():
    assert run_program(EXERCISE, '1\n20\n') == '1\n1\n4\n'

def test_change_8():
    assert run_program(EXERCISE, '2\n10\n') == '0\n1\n3\n'
