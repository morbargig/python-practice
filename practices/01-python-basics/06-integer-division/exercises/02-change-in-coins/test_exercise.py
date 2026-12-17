from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_change_26():
    expect_output(EXERCISE, '24\n50\n', 'tens 2\nfives 1\nones 1\n')

def test_no_change():
    expect_output(EXERCISE, '30\n30\n', 'tens 0\nfives 0\nones 0\n')

def test_change_4():
    expect_output(EXERCISE, '0\n4\n', 'tens 0\nfives 0\nones 4\n')

def test_change_19():
    expect_output(EXERCISE, '1\n20\n', 'tens 1\nfives 1\nones 4\n')

def test_change_8():
    expect_output(EXERCISE, '2\n10\n', 'tens 0\nfives 1\nones 3\n')
