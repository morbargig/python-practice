# Identify the Base Case

Functions · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p09` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Identify the base case of a recursive function. |
| Prerequisites | py.m14.rec.w06 |

## Task

Read this code. Do not copy it into `exercise.py`.

```python
def climb(n):
    if n == 1:
        return 1
    return n + climb(n - 1)
```

The domain is an integer `n` greater than or equal to 1.

Choose the base case. Exactly one choice is correct.

1. `n == 1`
2. `n == 0`
3. `n + climb(n - 1)`
4. `climb(n - 1)`

Then trace `climb(1)` and `climb(4)`.

Print three lines, in this form:

```text
choice NUMBER
climb 1 VALUE
climb 4 VALUE
```

Print and return stay different.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the three structured lines.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the structured lines by hand. This page does not show those lines.

### Example 2 — a different call

`climb(2)` returns `3`. That call is not the structured answer.

## Restrictions

- Work by hand before you run the shown code.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The domain starts at 1.
- Read the condition that returns without a recursive call.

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

- The base case is the condition that returns without a recursive call.
- Trace climb(4) down to climb(1).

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
python -m pytest practices/03-functions/03-recursion/exercises/25-identify-the-base-case
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The recursive line is chosen as the base case.
- A traced value is missing.
- Only the choice is printed.

The subject page is [README.md](../../README.md).

---

Previous: [Explain a Helper Function](../24-explain-a-helper-function/README.md) · Next: [Identify the Changing Argument](../26-identify-the-changing-argument/README.md)
