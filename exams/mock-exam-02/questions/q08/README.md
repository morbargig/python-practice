# Question 8. Framed matrices

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 8 |
| Section | C |
| Points | 17 |
| Learning objectives | Visit boundary cells and interior cells. Explain time complexity. Fill a matrix so a condition holds. |
| Prerequisites | Matrices, nested loops, and complexity |
| Assessment | Automated and manual |

A matrix has at least 3 rows and 3 columns.

A **boundary cell** is on the first row, the last row, the first column, or the last column.

An **interior cell** is any other cell.

A matrix is **framed** when every boundary value is strictly greater than every interior value.

Equal values are not allowed. Greater than does not include equality.

## Part a — 8 points

Write `is_framed`. Keep this signature:

```python
def is_framed(matrix):
```

Return `True` if the matrix is framed. Otherwise return `False`.

## Part b — 3 points

What is the time complexity of `is_framed`? Explain. Write the answer in `answer.md`.

## Part c — 6 points

Write `fill_framed`. Keep this signature:

```python
def fill_framed(matrix, low, high):
```

Change `matrix` in place. Fill every cell with an integer from `low` to `high`, inclusive, so that the matrix becomes framed. The range contains at least two different values. Do not rely on luck. The fill must guarantee the framed condition. You may use `random`.

## Restrictions

- Assume at least 3 rows and 3 columns.
- Keep the function names.
- Values written by `fill_framed` must stay between `low` and `high`, inclusive.

## Edge cases

- A 3 by 3 matrix.
- Equal boundary and interior values.
- One interior cell equal to a boundary cell.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Test

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q08
```

The Hebrew page is [README.he.md](README.he.md).
