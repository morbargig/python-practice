# Trace Returned Values

Functions · Trace table · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.t02` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Complete a return-value table in return order. |
| Prerequisites | py.m14.rec.t01 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def twice_sum(n):
    if n == 0:
        return 0
    return 2 + twice_sum(n - 1)


print(twice_sum(3))
```

Trace `twice_sum(3)` by hand. Print one labeled line for each returned value, in **return order**.

Return order means the order the calls return. The base case returns first. The first call returns last.

Use this table:

| Return | n | Returned value |
| --- | --- | --- |
|  |  |  |

Print one line for each row, in this form:

```text
return NUMBER n VALUE returned RESULT
```

Use one space between each part. Then the program in the task prints the final returned value. Your answer prints the four trace lines. It does not print only the final value.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print four labeled lines in return order.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

`twice_sum(1)` returns `2`. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- `twice_sum(0)` returns 0.
- The first call returns last.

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

- The base case returns first.
- Each waiting call then returns its own value.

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
python -m pytest practices/03-functions/03-recursion/exercises/16-trace-returned-values
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The rows are written in call order.
- Only the final value is printed.
- The labels are missing.

The subject page is [README.md](../../README.md).

---

Previous: [Trace Recursive Calls](../15-trace-recursive-calls/README.md) · Next: [Trace an Index Walk](../17-trace-an-index-walk/README.md)
