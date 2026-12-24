from pathlib import Path

from tests.exam_support import expect_exam_answers_started, expect_exam_mutate, expect_exam_return

EXERCISE = Path(__file__).resolve().parent


def _is_boundary(row, col, rows, cols):
    return row == 0 or col == 0 or row == rows - 1 or col == cols - 1


def _layered(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    boundary = []
    interior = []
    for row in range(rows):
        for col in range(cols):
            if _is_boundary(row, col, rows, cols):
                boundary.append(matrix[row][col])
            else:
                interior.append(matrix[row][col])
    return min(interior) >= max(boundary)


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


def test_fill_layered():
    matrix = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
    ]
    filled = expect_exam_mutate(EXERCISE, "fill_layered", (matrix, 2, 7))
    assert filled is not None
    for row in filled:
        for value in row:
            assert 2 <= value <= 7
    assert _layered(filled)


def test_written_answers_are_started():
    expect_exam_answers_started(EXERCISE / "answer.md")
