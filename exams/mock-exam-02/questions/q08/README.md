# Question 8. Framed matrices

Mock Exam 02 · Section C · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 8 |
| Section | C |
| Points | 17 |
| Learning objectives | Visit boundary cells and interior cells. Explain time complexity. Fill a matrix so a condition holds. |
| Prerequisites | Matrices, nested loops, and complexity |
| Assessment | Automated |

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

What is the time complexity of `is_framed`? Explain. Choose the quiz answer in `answers.json`. Leave a value as `null` until you choose.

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

## Quiz

### b1

What is the time complexity of is_framed for a matrix with r rows and c columns?

- `A`: O(r * c), because each cell can be visited
- `B`: O(1), because one comparison is enough
- `C`: O(r + c), because only one row is visited
- `D`: O(r * r * c), because every boundary cell is compared with every other boundary cell only

Choose exactly one option.

### b2

A framed check must compare boundary values with interior values.

- `T`: True
- `F`: False

Choose `T` or `F`.

## How to answer the quiz

1. Read the supplied Python code.
2. Study each question.
3. Choose the correct answer.
4. Start the quiz and choose the answers in the window.
5. Run the test.
6. Review the feedback.
7. Retry when an answer is incorrect.

Leave a value as `null` until you choose. Use option ids such as `"A"` or `"T"`. A multiple-select answer is a list, such as `["A", "B"]`.

This is unofficial practice. The public tests store the expected choices so they can grade correctness. Those choices are not hidden.

## Start the quiz

From the repository root:

```bash
python scripts/run_quiz.py exams/mock-exam-02/questions/q08
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-02/questions/q08
```

---

Previous: [Question 7. Trace a shifted match score](../q07/README.md) · Next: [Question 9. Ferry cabins](../q09/README.md)
