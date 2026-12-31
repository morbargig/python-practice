# Keep Two Values

Python Basics · Write code · Easy

| | |
| --- | --- |
| Subject | Variables |
| Exercise ID | `py.m01.var.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Keep two values in two variables and read one of them again. |
| Prerequisites | py.m01.var.e01 |

## Task

Read a name, then an age. Store the name in `name` and the age in `age`. Leave the age as text. Print the name, then the age, then the name again. The check reads both names.

## Input

Two lines. The first line is the name. The second line is the age.

Call `input()` with no message inside the parentheses.

## Output

Print three lines. The first and the third lines are the same name. The second line is the age.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
Ada
17
```

Output:

```text
Ada
17
Ada
```

## Restrictions

- Use two variables.
- Do not use a condition or a loop.

## Edge cases

- A one-letter name is still printed twice.
- The age stays text. Do not add 1.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/01-variables/exercises/05-keep-two-values
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Update a Stored Number](../04-update-a-stored-number/README.md) · Next: [16 — Trace Age Next Year](../02-trace-next-year/README.md)
