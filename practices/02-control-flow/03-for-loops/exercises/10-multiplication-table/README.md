# Multiplication Table

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print a one-row table with a counted loop. |
| Prerequisites | py.m02.for.e05 |

## Task

Read one integer N. Print 10 lines. Line k is `k x N = product` for k from 1 through 10. Use one space around `x` and around `=`.

## Input

Line 1 is N. It may be zero or negative.

Call `input()` with no message inside the parentheses.

## Output

Print exactly 10 lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
```

Output:

```text
1 x 3 = 3
2 x 3 = 6
3 x 3 = 9
4 x 3 = 12
5 x 3 = 15
6 x 3 = 18
7 x 3 = 21
8 x 3 = 24
9 x 3 = 27
10 x 3 = 30
```

### Example 2

Input:

```text
0
```

Output:

```text
1 x 0 = 0
2 x 0 = 0
3 x 0 = 0
4 x 0 = 0
5 x 0 = 0
6 x 0 = 0
7 x 0 = 0
8 x 0 = 0
9 x 0 = 0
10 x 0 = 0
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.
- This table is one loop. Do not use a nested loop.

## Edge cases

- N can be 0.
- N can be negative.
- There are always 10 lines.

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

- The row number runs from 1 to 10.
- The product is the row number times N.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/10-multiplication-table
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print Multiples](../09-print-multiples/README.md) · Next: [Numbers Divisible by K](../11-numbers-divisible-by-k/README.md)
