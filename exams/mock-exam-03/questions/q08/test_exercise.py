from pathlib import Path

from tests.exam_support import expect_quiz_question, expect_exam_mutate, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def test_is_rim():
    good = [
        [1, 1, 1],
        [1, 9, 1],
        [1, 1, 1],
    ]
    equal_interior = [
        [5, 5, 5],
        [5, 5, 5],
        [5, 5, 5],
    ]
    expect_exam_return(EXERCISE, "is_rim", (good,), True)
    expect_exam_return(EXERCISE, "is_rim", (equal_interior,), False)
    corner_high = [
        [9, 1, 1],
        [1, 8, 1],
        [1, 1, 1],
    ]
    expect_exam_return(EXERCISE, "is_rim", (corner_high,), False)
    wide_good = [
        [2, 2, 2, 2],
        [2, 7, 8, 2],
        [2, 2, 2, 2],
    ]
    expect_exam_return(EXERCISE, "is_rim", (wide_good,), True)
    one_equal = [
        [3, 3, 3],
        [3, 3, 3],
        [3, 3, 4],
    ]
    expect_exam_return(EXERCISE, "is_rim", (one_equal,), False)


def test_fill_rim():
    matrix = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    filled = expect_exam_mutate(EXERCISE, "fill_rim", (matrix, 2, 7))
    assert filled is not None
    assert filled != matrix
    for row in filled:
        assert len(row) == 4
        for value in row:
            assert 2 <= value <= 7
    assert filled[0][0] < filled[1][1]
    assert filled[0][1] < filled[1][1]
    assert filled[0][2] < filled[1][1]
    assert filled[0][3] < filled[1][1]
    assert filled[1][0] < filled[1][1]
    assert filled[1][3] < filled[1][1]
    assert filled[2][0] < filled[1][1]
    assert filled[2][1] < filled[1][1]
    assert filled[2][2] < filled[1][1]
    assert filled[2][3] < filled[1][1]
    assert filled[0][0] < filled[1][2]
    assert filled[0][1] < filled[1][2]
    assert filled[0][2] < filled[1][2]
    assert filled[0][3] < filled[1][2]
    assert filled[1][0] < filled[1][2]
    assert filled[1][3] < filled[1][2]
    assert filled[2][0] < filled[1][2]
    assert filled[2][1] < filled[1][2]
    assert filled[2][2] < filled[1][2]
    assert filled[2][3] < filled[1][2]

    square = [
        [1, 1, 1],
        [1, 1, 1],
        [1, 1, 1],
    ]
    filled_square = expect_exam_mutate(EXERCISE, "fill_rim", (square, 3, 5))
    assert filled_square is not None
    for row in filled_square:
        assert len(row) == 3
        for value in row:
            assert 3 <= value <= 5
    assert filled_square[0][0] < filled_square[1][1]
    assert filled_square[0][1] < filled_square[1][1]
    assert filled_square[0][2] < filled_square[1][1]
    assert filled_square[1][0] < filled_square[1][1]
    assert filled_square[1][2] < filled_square[1][1]
    assert filled_square[2][0] < filled_square[1][1]
    assert filled_square[2][1] < filled_square[1][1]
    assert filled_square[2][2] < filled_square[1][1]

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
