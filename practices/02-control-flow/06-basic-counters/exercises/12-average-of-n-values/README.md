# Average of N Values

Basic Counters and Accumulators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e09` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Divide a running sum by the count. |
| Prerequisites | py.m02.cnt.e08 |

## Task

Read N, then read N integers. N is at least 1. Print their average with exactly two digits after the decimal point. The values may be negative.

## Input

Line 1 is N. The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one number with two digits after the decimal point. Use `print(f"{average:.2f}")`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
4
5
6
```

Output:

```text
5.00
```

### Example 2

Input:

```text
2
-1
1
```

Output:

```text
0.00
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- One value is already the average.
- A positive and a negative can average to 0.00.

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

- Add the values first.
- Then divide by N.
- Use two decimal places.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/12-average-of-n-values
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Count Negative Inputs](../11-count-negative-inputs/README.md) · Next: [Trace a Maximum](../13-trace-a-maximum/README.md)
