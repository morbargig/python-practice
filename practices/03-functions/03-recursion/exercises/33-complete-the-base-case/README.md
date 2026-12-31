# Complete the Base Case

Functions · Complete the code · Beginner

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.c01` |
| Activity | Complete the code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write the missing base case of an even-number sum. |
| Prerequisites | py.m14.rec.d04 |

## Task

`add_even` is already started in `exercise.py`. The recursive line is already written. The base case is missing.

The domain is an even integer `n` greater than or equal to 0. `add_even` returns the sum of the even integers from `n` down to 2. `add_even(0)` returns 0.

Write the missing base case. Do not change the recursive line. Do not change `main`.

```python
def add_even(n):
    return n + add_even(n - 2)
```

Use recursion. Do not use a loop.

Print and return stay different. The function returns a value. `main` prints that value.

## Input

Line 1 is an even integer `n` greater than or equal to 0.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned value.

## Examples

### Example 1

Input:

```text
6
```

Returned value of `add_even(6)`:

```text
12
```

Printed line:

```text
12
```

### Example 2

`add_even(0)` returns `0`. `add_even(2)` returns `2`.

## Restrictions

- Keep the recursive line `return n + add_even(n - 2)`.
- Return the sum. Do not print inside `add_even`.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `0` returns 0.
- `2` returns 2.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Hints

<details>
<summary>Show a hint</summary>

- The recursive call uses `n - 2`.
- The stop must match that step.

</details>

## Where you write

Edit `exercise.py`. Replace `raise NotImplementedError` with the base case. Keep the recursive line.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/33-complete-the-base-case
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The base case is still missing.
- The base case returns 1.
- The recursive line is changed.

The subject page is [README.md](../../README.md).

---

Previous: [Debug a Zero Count](../32-debug-a-zero-count/README.md) · Next: [Complete the Recursive Step](../34-complete-the-recursive-step/README.md)
