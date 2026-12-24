# Question 2. Digit spans of neighboring numbers

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 2 |
| Section | A |
| Points | 12 |
| Learning objectives | Extract every digit of a positive integer. Compare adjacent list elements. Reuse a helper. |
| Prerequisites | Integer division, remainder, lists, and functions |
| Assessment | Automated |

The **digit span** of a positive integer is its largest digit minus its smallest digit.

Examples:

- The digit span of `452` is `3`, because `5 - 2 = 3`.
- The digit span of `19` is `8`.
- The digit span of `7` is `0`.
- The digit span of `100` is `1`.

A **same-span pair** is two adjacent numbers in a list that have the same digit span.

In `[452, 173, 808, 19, 91]` the digit spans are `3, 6, 8, 8, 8`. There are two same-span pairs.

## Part a — 6 points

Write `digit_span`. Keep this signature:

```python
def digit_span(number):
```

`number` is a positive integer. Return its digit span.

## Part b — 6 points

Write `count_same_span`. Keep this signature:

```python
def count_same_span(numbers):
```

`numbers` is a list of positive integers. Return how many same-span pairs the list contains. Use `digit_span`.

## Input

A positive integer, or a list of positive integers.

## Output

Both functions return an integer.

`count_same_span([452, 173, 808, 19, 91])` returns `2`.

## Restrictions

- Keep the function names.
- Use `digit_span` in `count_same_span`.
- Do not convert the number to a string.
- Do not add a library.
- Return the result. Do not print inside these functions.

## Edge cases

- A one-digit number has digit span 0.
- A list with fewer than two numbers has 0 same-span pairs.
- An empty list has 0 same-span pairs.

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
python -m pytest exams/mock-exam-02/questions/q02
```

The Hebrew page is [README.he.md](README.he.md).
