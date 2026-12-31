# Question 2. Positive numbers and rising pairs

Mock Exam 02 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 2 |
| Section | A |
| Points | 12 |
| Learning objectives | Decide whether an integer is positive. Count positive values in a list. Count adjacent pairs in which the second number is greater than the first. |
| Prerequisites | Comparisons, lists, loops, and functions |
| Assessment | Automated |

A **positive** number is an integer greater than 0. Zero is not positive. A negative number is not positive.

Examples of positive numbers: `1`, `4`, `20`.

Examples of numbers that are not positive: `0`, `-3`, `-8`.

An **adjacent pair** is two numbers that sit next to each other in a list. In `[1, 3, 2]`, the adjacent pairs are `1` and `3`, then `3` and `2`.

A **rising pair** is an adjacent pair in which the second number is greater than the first. Greater than does not include equality.

Overlapping adjacent pairs count separately. `[1, 3, 5]` has two rising pairs.

## Part a — 6 points

Write `count_positive`. Keep this signature:

```python
def count_positive(numbers):
```

`numbers` is a list of integers. Return how many numbers in the list are positive.

Examples:

```python
count_positive([3, -1, 0, 4, 2])  # 3
count_positive([-2, 0, -5])       # 0
count_positive([])               # 0
```

## Part b — 6 points

Write `count_rising_pairs`. Keep this signature:

```python
def count_rising_pairs(numbers):
```

`numbers` is a list of integers. Return how many adjacent pairs are rising pairs.

Examples:

```python
count_rising_pairs([1, 3, 2, 4, 5])  # 3
count_rising_pairs([5, 4, 3])        # 0
count_rising_pairs([2, 2, 3])        # 1
count_rising_pairs([])               # 0
```

Worked example for `[1, 3, 2, 4, 5]`:

- `1` and `3`: `3` is greater than `1`. Count 1.
- `3` and `2`: `2` is not greater than `3`. Do not count.
- `2` and `4`: `4` is greater than `2`. Count 2.
- `4` and `5`: `5` is greater than `4`. Count 3.

The function returns `3`.

`count_positive` counts positive numbers. `count_rising_pairs` counts rising pairs. You do not have to call `count_positive` from `count_rising_pairs`.

## Input

Both functions receive a list of integers. The list may be empty. The integers may be positive, negative, or zero.

## Output

Both functions return an integer. They do not print the result.

`return` gives a value back from the function. `print` writes text on the screen. These two functions must return the count. They must not print it.

`count_positive([3, -1, 0, 4, 2])` returns `3`.

`count_rising_pairs([1, 3, 5])` returns `2`.

## Restrictions

- Keep the function names `count_positive` and `count_rising_pairs`.
- Do not add a library.
- Return the result. Do not print inside these functions.
- Do not change the original list.

## Edge cases

- An empty list has 0 positive numbers and 0 rising pairs.
- A list with one number has 0 rising pairs.
- Zero is not positive.
- A negative number is not positive.
- Two equal neighbors are not a rising pair.
- Overlapping rising pairs count separately.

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

---

Previous: [Question 1. Ready garden tags](../q01/README.md) · Next: [Question 3. Trace a wave check](../q03/README.md)
