from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_change_26():
    expect_output(EXERCISE, '24\n50\n', '2\n1\n1\n')

def test_no_change():
    expect_output(EXERCISE, '30\n30\n', '0\n0\n0\n')

def test_change_4():
    expect_output(EXERCISE, '0\n4\n', '0\n0\n4\n')

def test_change_19():
    expect_output(EXERCISE, '1\n20\n', '1\n1\n4\n')

def test_change_8():
    expect_output(EXERCISE, '2\n10\n', '0\n1\n3\n')
