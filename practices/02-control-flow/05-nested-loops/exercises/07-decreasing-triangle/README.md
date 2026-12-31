# Decreasing Triangle

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Make each next row shorter. |
| Prerequisites | py.m02.nest.e03 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print N rows of stars. The first row has N stars. Each next row has one less star. The last row has one star.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print the triangle, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
***
**
*
```

### Example 2

Input:

```text
1
```

Output:

```text
*
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- The first row is the longest.
- The last row has one star.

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

- The row length can be `N - row + 1`.
- Stop the inner loop at that length.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/07-decreasing-triangle
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Increasing Triangle](../06-increasing-triangle/README.md) · Next: [Multiplication Grid](../08-multiplication-grid/README.md)
