# Trace Recursive Calls

Functions · Trace table · Easy

| | |
| --- | --- |
| Subject | Recursion |
| Exercise ID | `py.m14.rec.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Complete a call table in call order. |
| Prerequisites | py.m14.rec.p08 |

## Task

Read this program. Do not copy it into `exercise.py`.

```python
def down(n):
    print("call", n)
    if n == 1:
        return
    down(n - 1)


down(4)
```

Trace `down(4)` by hand. Print one labeled line for each call, in **call order**.

Call order means the order the calls start. It is not the order the calls return.

Use this table:

| Call | n | Base case? | Next call |
| --- | --- | --- | --- |
|  |  |  |  |

Print one line for each row, in this form:

```text
call NUMBER n VALUE base YES_OR_NO next NEXT
```

Use `yes` or `no`. Use `none` when there is no next call. Use one space between each part.

Print and return stay different. If the program prints a returned value, print that value. Do not print the word `return` unless the trace form asks for that label.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print four labeled lines in call order.

## Examples

### Example 1 — this exercise

Input:

The program reads no input.

Output:

Compute the lines by hand. This page does not show the output of the program in the task.

### Example 2 — a different call

A call of `down(1)` would have one row. That is not this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not copy the shown program into `exercise.py`.
- Do not add a library.
- Do not use a dictionary, a set, or a tuple.

## Edge cases

- The last call is the base case.
- The last call has no next call.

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

- Call 1 is the first call.
- Write `yes` or `no` for the base case.
- Write `none` when there is no next call.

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
python -m pytest practices/03-functions/03-recursion/exercises/15-trace-recursive-calls
```

A test failure names the check, the expected result, the actual result, a hint, and a page to review.

A passing test checks the printed lines. Work by hand before you run the shown program.

These public tests store the expected lines so they can check the result. A person who reads the test file can see those lines. They are not hidden.

## Common mistakes

- The rows are written in return order.
- The labels are missing.
- The base-case row is missing.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Two Function Calls](../14-predict-two-function-calls/README.md) · Next: [Trace Returned Values](../16-trace-returned-values/README.md)
