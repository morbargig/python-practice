# Square of Numbers

Nested Loops · Write code · Easy

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e02` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Repeat a row of numbers once for each outer pass. |
| Prerequisites | py.m02.nest.e01 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print N rows. Each row is the integers 1 through N, separated by one space, with no extra space at the end.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print the square, or no lines.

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
1 2 3
1 2 3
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

- N equal to 1 prints one number.
- N equal to 0 prints no lines.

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

- The inner loop builds one row.
- Print the row after the inner loop.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/03-square-of-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Rectangle of Stars](../02-rectangle-of-stars/README.md) · Next: [Trace Outer and Inner](../04-trace-outer-and-inner/README.md)
