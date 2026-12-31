# Determine When Recursion Stops

Recursion · Predict the output · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p11` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Compare `n == 0` with `n <= 0` when the input can be negative. |
| Prerequisites | py.m14.rec.p10 |

## Task

Read this code. Do not copy it into `exercise.py`.

```python
def first(n):
    if n == 0:
        return 0
    return n + first(n - 1)


def second(n):
    if n <= 0:
        return 0
    return n + second(n - 1)
```

The domain for this question includes negative integers, 0, and positive integers.

Trace these calls:

- `first(3)`
- `second(3)`
- `second(-1)`
- `first(-1)`

Print four lines, in this form:

```text
first 3 VALUE
second 3 VALUE
second -1 VALUE
first -1 RESULT
```

If a call raises `RecursionError`, write `RecursionError` as the result. Do not write a returned number for that call.

Print and return stay different.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the four structured lines.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

`second(0)` returns `0`. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown code.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `first(0)` returns 0.
- The domain includes negative integers.
- Read each base-case test.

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

- Read each base-case test.
- Trace a negative input on each function.

</details>

## Where you write

Edit `exercise.py`. Write the structured print lines inside `main()`. Leave the last lines that call `main()`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/27-determine-when-recursion-stops
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- A result is missing.
- The labels are missing.
- The two functions are treated as the same for every input.

The subject page is [README.md](../../README.md).

---

Previous: [Identify the Changing Argument](../26-identify-the-changing-argument/README.md) · Next: [Compare Two Recursive Functions](../28-compare-two-recursive-functions/README.md)
