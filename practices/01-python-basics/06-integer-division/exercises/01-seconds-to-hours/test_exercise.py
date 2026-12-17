from pathlib import Path

from tests.support import expect_program

EXERCISE = Path(__file__).resolve().parent

def test_zero():
    expect_program(EXERCISE, '0\n', 'hours 0\nminutes 0\nseconds 0\n', names={"hours": 0, "minutes": 0, "seconds": 0})

def test_example():
    expect_program(EXERCISE, '3723\n', 'hours 1\nminutes 2\nseconds 3\n', names={"hours": 1, "minutes": 2, "seconds": 3})

def test_under_one_minute():
    expect_program(EXERCISE, '59\n', 'hours 0\nminutes 0\nseconds 59\n', names={"hours": 0, "minutes": 0, "seconds": 59})

def test_exact_hour():
    expect_program(EXERCISE, '3600\n', 'hours 1\nminutes 0\nseconds 0\n', names={"hours": 1, "minutes": 0, "seconds": 0})
