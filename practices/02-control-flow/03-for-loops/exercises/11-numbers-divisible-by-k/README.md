# Numbers Divisible by K

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e07` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Put a condition inside a counted loop. |
| Prerequisites | py.m02.for.e06 |

## Task

Read N and K. K is not zero. Print every integer from 1 through N that is divisible by K. If N is less than 1, print no lines. Use a condition inside the loop.

## Input

Line 1 is N. Line 2 is K.

Call `input()` with no message inside the parentheses.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
10
3
```

Output:

```text
3
6
9
```

### Example 2

Input:

```text
3
5
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use for and range().
- Do not use while.
- Use `if` inside the loop.
- Do not use the step to skip values.

## Edge cases

- An empty range prints no lines.
- K equal to 1 prints every integer from 1 through N.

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

- Visit every integer from 1 through N.
- Print it only when the remainder is 0.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/11-numbers-divisible-by-k
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Multiplication Table](../10-multiplication-table/README.md) · Next: [Loop and Condition](../12-loop-and-condition/README.md)
