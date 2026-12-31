# Increasing Triangle

Nested Loops · Write code · Intermediate

| | |
| --- | --- |
| Subject | Nested Loops |
| Exercise ID | `py.m02.nest.e03` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Let the inner loop depend on the outer value. |
| Prerequisites | py.m02.nest.c01 |

## Task

Read N. If N is less than 1, print no lines. Otherwise print N rows of stars. Row 1 has one star. Each next row has one more star. There are no spaces.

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
*
**
***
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

- The first row has one star.
- The last row has N stars.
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

- The outer value can be the row length.
- The inner loop repeats that many times.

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
python -m pytest practices/02-control-flow/05-nested-loops/exercises/06-increasing-triangle
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Complete the Inner Loop](../05-complete-the-inner-loop/README.md) · Next: [Decreasing Triangle](../07-decreasing-triangle/README.md)
