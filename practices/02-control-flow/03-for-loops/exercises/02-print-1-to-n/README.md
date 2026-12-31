# Print 1 to N

Control Flow · Write code · Easy

| | |
| --- | --- |
| Subject | For Loops |
| Exercise ID | `py.m02.for.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Print each integer from 1 through N with range(). |
| Prerequisites | py.m02.for.p01 |

## Task

Read one integer N. Print the integers from 1 through N, one per line. If N is less than 1, print no lines. N itself is included.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one integer per line, or no lines.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
1
2
3
4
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

- N equal to 1 prints one line.
- N equal to 0 prints no lines.
- A negative N prints no lines.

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

- `range` stops before the stop value.
- Use `N + 1` when N must be printed.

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
python -m pytest practices/02-control-flow/03-for-loops/exercises/02-print-1-to-n
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a Range](../01-predict-a-range/README.md) · Next: [Print N to 1](../03-print-n-to-1/README.md)
