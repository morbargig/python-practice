# Multiplication Grid

Nested Loops · Write code · Intermediate

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print the product of the outer and inner values. |
| Prerequisites | py.m02.nest.e04 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print N rows. Row r contains the products `r * 1`, `r * 2`, through `r * N`. Separate the numbers with one space. Do not add a space at the end of a row.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print the grid, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
1 2 3
2 4 6
3 6 9
```

### Example 2

Input:

```text
1
```

Output:

```text
1
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.

## Edge cases

- A 1 by 1 grid prints 1.
- 0 prints no lines.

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

- The outer value is the row.
- The inner value is the column.
- Print their product.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/08-multiplication-grid
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Decreasing Triangle](../07-decreasing-triangle/README.md) · Next: [All Number Pairs](../09-all-number-pairs/README.md)
