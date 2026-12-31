# Trace Two Cooperating Functions

Recursion · Trace table · Advanced

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.t04` |
| Activity | Trace table |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Trace returned values when two functions call each other. |
| Prerequisites | py.m14.rec.t03 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def take(n):
    if n <= 0:
        return 0
    return n + skip(n - 1)


def skip(n):
    if n <= 0:
        return 0
    return take(n - 1)


print(take(5))
```

Trace `take(5)` by hand. Print one labeled line for each call, in **return order**.

The first return is the first base case that finishes. The first call, `take(5)`, returns last.

Use this table:

| Return | Function | n | Base case? | Returned value |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

Print one line for each row, in this form:

```text
return NUMBER function NAME n VALUE base YES_OR_NO returned RESULT
```

Use `yes` or `no`. Use one space between each part.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print six labeled lines in return order.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

`take(1)` returns `1`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `take(0)` returns 0.
- `skip(0)` returns 0.
- `skip` does not add its own `n`.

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

- `take` adds `n` and then calls `skip`.
- `skip` does not add `n`.
- Write the returns in return order.

</details>

## Where you write

Edit `exercise.py`. Write the labeled trace lines inside `main()`. Leave the last lines that call `main()`.

Do not copy the shown program into `exercise.py`.

## How to submit

The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion/exercises/18-trace-two-cooperating-functions
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- A traced value is missing.
- The function name is missing.
- The rows are written in call order.

The subject page is [README.md](../../README.md).

---

Previous: [Trace an Index Walk](../17-trace-an-index-walk/README.md) · Next: [Explain a Number Function](../19-explain-a-number-function/README.md)
