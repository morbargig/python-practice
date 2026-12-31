# All Number Pairs

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print every pair from a range. |
| Prerequisites | py.m02.nest.e05 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print every pair `a b` where a and b each run from 1 through N. a changes only after every b has been printed. Separate a and b with one space.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one pair per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
```

Output:

```text
1 1
1 2
2 1
2 2
```

### Example 2

Input:

```text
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

- N equal to 1 prints one pair.
- The number of lines is N times N.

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

- Use one loop for a.
- Use another loop for b.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/09-all-number-pairs
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Multiplication Grid](../08-multiplication-grid/README.md) · Next: [Print Coordinates](../10-print-coordinates/README.md)
