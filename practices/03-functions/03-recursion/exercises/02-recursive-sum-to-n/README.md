# Sum to N

Functions · Write code · Beginner

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e02` |
| Activity | Write code |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Return the sum from 1 to n with recursion. |
| Prerequisites | py.m14.rec.e01 |

## Task

Write `sum_to_n` and `main` in `exercise.py`. Keep this signature:

```python
def sum_to_n(n):
```

`sum_to_n` returns the sum of the integers from 1 to `n`. If `n` is 0, it returns 0. Use recursion. Do not use a loop.

Do not print inside `sum_to_n`. Do not read input inside `sum_to_n`.

`main` reads one integer and prints the returned value.

The input `n` is 0 or greater.

## Input

Line 1 is an integer `n`. `n` is 0 or greater.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned sum.

Print and return are different. The function returns. `main` prints.

## Examples

### Example 1

Input:

```text
3
```

Returned value of `sum_to_n(3)`:

```text
6
```

Printed line:

```text
6
```

### Example 2

Input:

```text
0
```

The returned value is `0`. `main` prints `0`.

## Restrictions

- Keep the name `sum_to_n` and the parameter `n`.
- Return the sum. Do not print inside `sum_to_n`.
- Use recursion. Do not use a loop.
- Do not add a library.

## Edge cases

- `sum_to_n(0)` returns 0.
- `sum_to_n(1)` returns 1.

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

- The base case returns 0 when `n` is 0.
- The recursive case returns `n + sum_to_n(n - 1)`.
- `main` prints the returned value.

</details>

## Where you write

Edit `exercise.py`. Write `sum_to_n` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished functions raise `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/02-recursive-sum-to-n
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

## Common mistakes

- `sum_to_n` prints the sum and returns nothing.
- The base case returns 1 when `n` is 0.
- The recursive call does not use a smaller number.

The subject page is [README.md](../../README.md).

---

Previous: [Recursive Countdown](../01-recursive-countdown/README.md) · Next: [Factorial](../03-factorial/README.md)
