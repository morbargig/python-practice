# Complete the Inner Loop

Control Flow · Complete the code · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add the inner loop that builds one row. |
| Prerequisites | py.m02.nest.t01 |

## Task

Read rows and columns. Print a rectangle of stars, the same shape as Rectangle of Stars.

```python
rows = int(input())
cols = int(input())
for _row in range(rows):
    line = ""
    # Add one star for each column, then print the line.
```

Write the inner loop. The starter only reads the two numbers.

## Input

Line 1 is the number of rows. Line 2 is the number of columns.

`exercise.py` already reads those lines. Do not call `input()` again.

## Output

Print the rows of stars. If either number is less than 1, print no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
4
```

Output:

```text
****
****
```

### Example 2

Input:

```text
0
3
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- The inner loop runs once per column.
- Zero columns prints no lines.
- Zero rows prints no lines.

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

- Start each row from an empty line.
- Add one star per inner pass.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/05-nested-loops/exercises/05-complete-the-inner-loop
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace Outer and Inner](../04-trace-outer-and-inner/README.md) · Next: [Increasing Triangle](../06-increasing-triangle/README.md)
