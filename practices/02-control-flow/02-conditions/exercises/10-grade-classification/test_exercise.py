from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    expect_output(EXERCISE, '0\n', 'Fail\n')

def test_fail_end():
    expect_output(EXERCISE, '59\n', 'Fail\n')

def test_pass_start():
    expect_output(EXERCISE, '60\n', 'Pass\n')

def test_pass_end():
    expect_output(EXERCISE, '74\n', 'Pass\n')

def test_good_start():
    expect_output(EXERCISE, '75\n', 'Good\n')

def test_good_end():
    expect_output(EXERCISE, '89\n', 'Good\n')

def test_excellent_start():
    expect_output(EXERCISE, '90\n', 'Excellent\n')

def test_hundred():
    expect_output(EXERCISE, '100\n', 'Excellent\n')
