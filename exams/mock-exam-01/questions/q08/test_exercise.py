from pathlib import Path

from tests.exam_support import expect_quiz_question, expect_exam_mutate, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_is_layered():
    good = [
        [1, 2, 1],
        [2, 5, 2],
        [1, 2, 1],
    ]
    bad_interior = [
        [3, 3, 3],
        [3, 2, 3],
        [3, 3, 3],
    ]
    equal = [
        [4, 4, 4, 4],
        [4, 4, 4, 4],
        [4, 4, 4, 4],
    ]
    expect_exam_return(EXERCISE, "is_layered", (good,), True)
    expect_exam_return(EXERCISE, "is_layered", (bad_interior,), False)
    expect_exam_return(EXERCISE, "is_layered", (equal,), True)
    corner_high = [
        [9, 1, 1],
        [1, 8, 1],
        [1, 1, 1],
    ]
    expect_exam_return(EXERCISE, "is_layered", (corner_high,), False)
    side_high = [
        [1, 7, 1],
        [1, 6, 1],
        [1, 1, 1],
    ]
    expect_exam_return(EXERCISE, "is_layered", (side_high,), False)
    wide_good = [
        [2, 2, 2, 2],
        [2, 4, 5, 2],
        [2, 2, 2, 2],
    ]
    expect_exam_return(EXERCISE, "is_layered", (wide_good,), True)


def test_fill_layered():
    matrix = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    filled = expect_exam_mutate(EXERCISE, "fill_layered", (matrix, 2, 7))
    assert filled is not None
    assert filled != matrix
    for row in filled:
        assert len(row) == 4
        for value in row:
            assert 2 <= value <= 7
    # Check this one 3 by 4 result. Do not rebuild a general checker here.
    assert filled[1][1] >= filled[0][0]
    assert filled[1][1] >= filled[0][1]
    assert filled[1][1] >= filled[0][2]
    assert filled[1][1] >= filled[0][3]
    assert filled[1][1] >= filled[1][0]
    assert filled[1][1] >= filled[1][3]
    assert filled[1][1] >= filled[2][0]
    assert filled[1][1] >= filled[2][1]
    assert filled[1][1] >= filled[2][2]
    assert filled[1][1] >= filled[2][3]
    assert filled[1][2] >= filled[0][0]
    assert filled[1][2] >= filled[0][1]
    assert filled[1][2] >= filled[0][2]
    assert filled[1][2] >= filled[0][3]
    assert filled[1][2] >= filled[1][0]
    assert filled[1][2] >= filled[1][3]
    assert filled[1][2] >= filled[2][0]
    assert filled[1][2] >= filled[2][1]
    assert filled[1][2] >= filled[2][2]
    assert filled[1][2] >= filled[2][3]

    square = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1],
    ]
    filled_square = expect_exam_mutate(EXERCISE, "fill_layered", (square, 3, 5))
    assert filled_square is not None
    for row in filled_square:
        assert len(row) == 3
        for value in row:
            assert 3 <= value <= 5
    assert filled_square[1][1] >= filled_square[0][0]
    assert filled_square[1][1] >= filled_square[0][1]
    assert filled_square[1][1] >= filled_square[0][2]
    assert filled_square[1][1] >= filled_square[1][0]
    assert filled_square[1][1] >= filled_square[1][2]
    assert filled_square[1][1] >= filled_square[2][0]
    assert filled_square[1][1] >= filled_square[2][1]
    assert filled_square[1][1] >= filled_square[2][2]

# Public tests must store the expected choices to grade this unofficial quiz.
# A reader of this file can see those choices. They are not hidden.

def test_quiz_b1():
    expect_quiz_question(
        EXERCISE,
        'b1',
        'A',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )

def test_quiz_b2():
    expect_quiz_question(
        EXERCISE,
        'b2',
        'T',
        hint="Trace the given code. Then choose one answer.",
        review="The failure names the question. It does not print the correct choice.",
    )
