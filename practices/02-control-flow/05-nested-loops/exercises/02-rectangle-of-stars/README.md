# Rectangle of Stars

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use an inner loop to build each row. |
| Prerequisites | py.m02.nest.p01 |

## Task

Read the number of rows and the number of columns. Print that many rows. Each row is that many `*` characters and no spaces. If either number is less than 1, print no lines. Build each row one star at a time in the inner loop.

## Input

Line 1 is the number of rows. Line 2 is the number of columns.

Call `input()` with no message inside the parentheses.

## Output

Print the rows of stars, or no lines.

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
***
***
```

### Example 2

Input:

```text
1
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
- Build each line in the inner loop.

## Edge cases

- Zero rows prints nothing.
- Zero columns prints nothing.
- One cell prints one star.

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

- The outer loop runs once per row.
- The inner loop adds one star per column.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/02-rectangle-of-stars
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict Nested Output](../01-predict-nested-output/README.md) · Next: [Square of Numbers](../03-square-of-numbers/README.md)
