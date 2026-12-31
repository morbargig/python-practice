# Write from a Trace

Functions · Write code · Challenge

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.e07` |
| Activity | Write code |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Write a short recursive digit function from traced returned values. |
| Prerequisites | py.m14.rec.c03 |

## Task

A function `keep_large_digits(n)` was traced on several inputs. The domain is an integer `n` greater than or equal to 0.

| Call | Returned value |
| --- | --- |
| `keep_large_digits(0)` | 0 |
| `keep_large_digits(5)` | 0 |
| `keep_large_digits(6)` | 6 |
| `keep_large_digits(8)` | 8 |
| `keep_large_digits(58)` | 8 |
| `keep_large_digits(582)` | 8 |
| `keep_large_digits(9)` | 9 |
| `keep_large_digits(97)` | 16 |
| `keep_large_digits(975)` | 16 |
| `keep_large_digits(123)` | 0 |

Write `keep_large_digits` so that it matches these traces and the same rule on other inputs in the domain. Write `main` so that it reads `n` and prints the returned value.

Use recursion. Do not use a loop. Do not turn the number into a string.

The table shows returned values. It does not show the code.

Print and return stay different. The function returns a value. `main` prints that value.

## Input

Line 1 is an integer `n` greater than or equal to 0.

Call `input()` with no message inside the parentheses.

## Output

Print one line: the returned value.

## Examples

### Example 1

Input:

```text
582
```

Returned value of `keep_large_digits(582)`:

```text
8
```

Printed line:

```text
8
```

### Example 2

`keep_large_digits(123)` returns `0`. `keep_large_digits(975)` returns `16`.

## Restrictions

- Keep the name `keep_large_digits` and the parameter `n`.
- Return the value. Do not print inside `keep_large_digits`.
- Use recursion. Do not use a loop.
- Do not convert the number to a string.
- Do not add a library.

## Edge cases

- `0` returns 0.
- Compare the one-digit rows with the longer rows.
- Greater than does not include equal.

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

- Compare the one-digit rows with the longer rows.
- A last digit can be kept or skipped. The remaining digits use the same rule.

</details>

## Where you write

Edit `exercise.py`. Write `keep_large_digits` and `main`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/36-write-from-a-trace
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the returned value and the printed line. It does not prove that the function used recursion.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- Every digit is added.
- A digit equal to 5 is kept.
- The number is converted to a string.

The subject page is [README.md](../../README.md).

---

Previous: [Fix the Helper Count](../35-fix-the-helper-count/README.md) · Next: End
