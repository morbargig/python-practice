# Question 8. Rim matrices

Mock Exam 03 · Section C · Automated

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

A matrix is a **rim matrix** when every boundary value is strictly less than every interior value.

Equal values are not allowed. Less than does not include equality.

## Part a — 8 points

Write `is_rim`. Keep this signature:

```python
def is_rim(matrix):
```

Return `True` if the matrix is a rim matrix. Otherwise return `False`.

## Part b — 3 points

What is the time complexity of `is_rim`? Explain. Choose the quiz answer in `answers.json`. Leave a value as `null` until you choose.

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

## Quiz

### b1

What is the time complexity of is_rim for a matrix with r rows and c columns?

- `A`: O(r * c), because each cell can be visited
- `B`: O(1), because one comparison is enough
- `C`: O(r + c), because only the first row is visited
- `D`: O(2), because a matrix has two kinds of cells

Choose exactly one option.

### b2

A rim check must compare boundary values with interior values.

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
python scripts/run_quiz.py exams/mock-exam-03/questions/q08
```

On some computers the command is `python3`.

Choose your answers in the window.

Your answers will be saved automatically in `answers.json`.

If a window cannot open, the same command uses the terminal.

Do not edit `answers.json` by hand.

## Check your answers

From the repository root:

```bash
python -m pytest exams/mock-exam-03/questions/q08
```

---

Previous: [Question 7. Trace a reverse pair score](../q07/README.md) · Next: [Question 9. Hotel rooms](../q09/README.md)
