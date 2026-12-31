# Print Multiples

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Use the step of range() to print multiples. |
| Prerequisites | py.m02.for.e04 |

## Task

Read a factor and a limit. The factor is an integer greater than or equal to 1. Print the multiples of the factor that are greater than or equal to the factor and less than or equal to the limit. If the limit is smaller than the factor, print no lines.

## Input

Line 1 is the factor. Line 2 is the limit.

Call `input()` with no message inside the parentheses.

## Output

Print one multiple per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
12
```

Output:

```text
3
6
9
12
```

### Example 2

Input:

```text
4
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

- The factor itself is printed when it is within the limit.
- A short limit prints no lines.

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

- Start at the factor.
- Step by the factor.
- Stop after the limit.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/09-print-multiples
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print Odd Numbers](../08-print-odd-numbers/README.md) · Next: [Multiplication Table](../10-multiplication-table/README.md)
