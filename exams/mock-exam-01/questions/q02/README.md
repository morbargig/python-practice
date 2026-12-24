# Question 2. Edge sums of neighboring numbers

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 2 |
| Section | A |
| Points | 12 |
| Learning objectives | Extract the first digit and the last digit. Compare adjacent list elements. Reuse a helper. |
| Prerequisites | Integer division, remainder, lists, and functions |
| Assessment | Automated |

The **edge sum** of a positive integer is its first digit plus its last digit.

Examples:

- The edge sum of `452` is `6`.
- The edge sum of `19` is `10`.
- The edge sum of `9` is `18`.

A **matching pair** is two adjacent numbers in a list that have the same edge sum.

In `[15, 24, 33, 8, 17]` the edge sums are `6, 6, 6, 16, 8`. There are two matching pairs.

## Part a — 6 points

Write `edge_sum`. Keep this signature:

```python
def edge_sum(number):
```

`number` is a positive integer. Return its edge sum.

## Part b — 6 points

Write `count_matching_pairs`. Keep this signature:

```python
def count_matching_pairs(numbers):
```

`numbers` is a list of positive integers. Return how many matching pairs the list contains. Use `edge_sum`.

## Input

A positive integer, or a list of positive integers.

## Output

Both functions return an integer.

`count_matching_pairs([15, 24, 33, 8, 17])` returns `2`.

## Restrictions

- Keep the function names.
- Use `edge_sum` in `count_matching_pairs`.
- Do not convert the number to a string.
- Do not add a library.
- Return the result. Do not print inside these functions.

## Edge cases

- A one-digit number uses that digit twice.
- A list with fewer than two numbers has 0 matching pairs.
- An empty list has 0 matching pairs.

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
python -m pytest exams/mock-exam-01/questions/q02
```

The Hebrew page is [README.he.md](README.he.md).
