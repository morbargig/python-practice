# Question 8. Rim matrices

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

A matrix is a **rim matrix** when every boundary value is strictly less than every interior value.

Equal values are not allowed. Less than does not include equality.

## Part a — 8 points

Write `is_rim`. Keep this signature:

```python
def is_rim(matrix):
```

Return `True` if the matrix is a rim matrix. Otherwise return `False`.

## Part b — 3 points

What is the time complexity of `is_rim`? Explain. Write the answer in `answer.md`.

## Part c — 6 points

Write `fill_rim`. Keep this signature:

```python
def fill_rim(matrix, low, high):
```

Change the matrix in place so that it becomes a rim matrix. Every value must stay between `low` and `high` inclusive. Assume `high` is at least `low + 1`. Do not rely on chance. Guarantee the rim condition.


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
python -m pytest exams/mock-exam-03/questions/q08
```

The Hebrew page is [README.he.md](README.he.md).
