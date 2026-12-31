# Print Coordinates

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e07` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Walk rows and columns that may differ. |
| Prerequisites | py.m02.nest.e06 |

## Task

Read the number of rows and the number of columns. If either is less than 1, print no lines. Otherwise print each coordinate `row col`, starting at 1. Finish every column in a row before the next row. This is the same walk you will later use for a matrix. Do not store the coordinates in a list.

## Input

Line 1 is the number of rows. Line 2 is the number of columns.

Call `input()` with no message inside the parentheses.

## Output

Print one coordinate per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
3
```

Output:

```text
1 1
1 2
1 3
2 1
2 2
2 3
```

### Example 2

Input:

```text
1
1
```

Output:

```text
1 1
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- Rows and columns can differ.
- Zero rows prints nothing.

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

- The outer loop is the row.
- The inner loop is the column.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/10-print-coordinates
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [All Number Pairs](../09-all-number-pairs/README.md) · Next: [Explain Outer and Inner](../11-explain-outer-and-inner/README.md)
