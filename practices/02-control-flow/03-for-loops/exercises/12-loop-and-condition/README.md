# Loop and Condition

Control Flow · Write code · Intermediate

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e08` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Print only the values in a range that pass a comparison. |
| Prerequisites | py.m02.for.e07 |

## Task

Read N and a limit. Print every integer from 1 through N that is greater than the limit. If none are greater, print no lines.

## Input

Line 1 is N. Line 2 is the limit. The limit may be negative or zero.

Call `input()` with no message inside the parentheses.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
5
3
```

Output:

```text
4
5
```

### Example 2

Input:

```text
5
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

## Edge cases

- A value equal to the limit is not printed.
- A negative limit can leave every positive value printed.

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

- Greater than does not include an equal value.
- The loop still visits the small values. It does not print them.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/12-loop-and-condition
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Numbers Divisible by K](../11-numbers-divisible-by-k/README.md) · Next: [Explain Stop and Step](../13-explain-stop-and-step/README.md)
