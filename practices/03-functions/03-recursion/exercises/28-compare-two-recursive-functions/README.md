# Compare Two Recursive Functions

Functions · Predict the output · Advanced

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.p12` |
| Activity | Predict the output |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Compare two similar recursive implementations on the same inputs. |
| Prerequisites | py.m14.rec.p11 |

## Task

Read this code. Do not copy it into `exercise.py`.

```python
def left(n):
    if n < 1:
        return 0
    return n + left(n - 2)


def right(n):
    if n < 1:
        return 0
    return n + right(n - 1)
```

The domain is an integer `n`. Both functions use the same base case. The recursive step is different.

Trace these calls:

- `left(5)`
- `right(5)`
- `left(6)`
- `right(6)`

Print four lines, in this form:

```text
left 5 VALUE
right 5 VALUE
left 6 VALUE
right 6 VALUE
```

Then decide whether the two functions return the same value for every integer `n`. You do not print that decision. Use it when you check your traces.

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

`left(1)` returns `1` and `right(1)` returns `1`. Those calls are not the structured answer.

## Restrictions

- Work by hand before you run the shown code.
- Keep the structured labels named on this page.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `left(0)` returns 0.
- `right(0)` returns 0.
- Read the recursive step of each function.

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

- Write the values each function adds.
- `n - 2` and `n - 1` do not visit the same numbers.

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
python -m pytest practices/03-functions/03-recursion/exercises/28-compare-two-recursive-functions
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- A traced value is missing.
- The labels are missing.
- The two functions are treated as the same for every input.

The subject page is [README.md](../../README.md).

---

Previous: [Determine When Recursion Stops](../27-determine-when-recursion-stops/README.md) · Next: [Debug a Countdown](../29-debug-a-countdown/README.md)
