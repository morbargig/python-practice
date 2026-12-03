from pathlib import Path

from tests.support import expect_output

EXERCISE = Path(__file__).resolve().parent

def test_three():
    expect_output(EXERCISE, '3\n', '1 x 3 = 3\n2 x 3 = 6\n3 x 3 = 9\n4 x 3 = 12\n5 x 3 = 15\n6 x 3 = 18\n7 x 3 = 21\n8 x 3 = 24\n9 x 3 = 27\n10 x 3 = 30\n')

def test_zero():
    expect_output(EXERCISE, '0\n', '1 x 0 = 0\n2 x 0 = 0\n3 x 0 = 0\n4 x 0 = 0\n5 x 0 = 0\n6 x 0 = 0\n7 x 0 = 0\n8 x 0 = 0\n9 x 0 = 0\n10 x 0 = 0\n')

def test_negative():
    expect_output(EXERCISE, '-2\n', '1 x -2 = -2\n2 x -2 = -4\n3 x -2 = -6\n4 x -2 = -8\n5 x -2 = -10\n6 x -2 = -12\n7 x -2 = -14\n8 x -2 = -16\n9 x -2 = -18\n10 x -2 = -20\n')
