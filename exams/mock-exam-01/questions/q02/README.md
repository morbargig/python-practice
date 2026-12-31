# Question 2. Even numbers and adjacent pairs

Mock Exam 01 · Section A · Automated

This is unofficial practice material. It is not an official Mahat examination.

| | |
| --- | --- |
| Question | 2 |
| Section | A |
| Points | 12 |
| Learning objectives | Decide whether an integer is even. Count even values in a list. Count adjacent pairs of even numbers. |
| Prerequisites | Remainder, lists, loops, and functions |
| Assessment | Automated |

An **even** number is an integer that is divisible by 2 without a remainder. In Python, `number % 2 == 0` is `True` when `number` is even.

Examples of even numbers: `0`, `2`, `4`, `-6`.

Examples of numbers that are not even: `1`, `3`, `-5`.

An **adjacent pair** is two numbers that sit next to each other in a list. In `[2, 4, 6]`, the adjacent pairs are `2` and `4`, then `4` and `6`.

An **adjacent even pair** is an adjacent pair in which both numbers are even.

Overlapping adjacent pairs count separately. `[2, 4, 6]` has two adjacent even pairs.

## Part a — 6 points

Write `count_even`. Keep this signature:

```python
def count_even(numbers):
```

`numbers` is a list of integers. Return how many numbers in the list are even.

Examples:

```python
count_even([2, 3, 4, 5, 6])  # 3
count_even([1, 3, 5])        # 0
count_even([])               # 0
```

## Part b — 6 points

Write `count_even_pairs`. Keep this signature:

```python
def count_even_pairs(numbers):
```

`numbers` is a list of integers. Return how many adjacent pairs contain two even numbers.

Examples:

```python
count_even_pairs([2, 4, 6, 3, 8])  # 2
count_even_pairs([2, 3, 4])        # 0
count_even_pairs([2, 4])           # 1
count_even_pairs([])               # 0
```

Worked example for `[2, 4, 6, 3, 8]`:

- `2` and `4` are both even. Count 1.
- `4` and `6` are both even. Count 2.
- `6` and `3`: `3` is not even. Do not count.
- `3` and `8`: `3` is not even. Do not count.

The function returns `2`.

`count_even` counts even numbers. `count_even_pairs` counts adjacent even pairs. You do not have to call `count_even` from `count_even_pairs`.

## Input

Both functions receive a list of integers. The list may be empty. The integers may be positive, negative, or zero.

## Output

Both functions return an integer. They do not print the result.

`return` gives a value back from the function. `print` writes text on the screen. These two functions must return the count. They must not print it.

`count_even([2, 3, 4, 5, 6])` returns `3`.

`count_even_pairs([2, 4, 6])` returns `2`.

## Restrictions

- Keep the function names `count_even` and `count_even_pairs`.
- Do not add a library.
- Return the result. Do not print inside these functions.
- Do not change the original list.

## Edge cases

- An empty list has 0 even numbers and 0 adjacent even pairs.
- A list with one number has 0 adjacent even pairs.
- Zero is even.
- A negative even number, such as `-4`, is even.
- Overlapping adjacent even pairs count separately.
- A list with even numbers that are not next to each other has 0 adjacent even pairs.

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

---

Previous: [Question 1. Stable shelf labels](../q01/README.md) · Next: [Question 3. Trace a valley check](../q03/README.md)
