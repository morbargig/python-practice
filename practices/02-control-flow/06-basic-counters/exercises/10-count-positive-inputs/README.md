# Count Positive Inputs

Basic Counters and Accumulators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e07` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count matching input without storing it. |
| Prerequisites | py.m02.cnt.e06 |

## Task

Read N, then read N integers. Print how many of those integers are greater than zero. Zero is not positive. If N is 0, print 0. Do not store the integers in a list.

## Input

Line 1 is N. The next N lines are integers.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
1
-2
0
3
```

Output:

```text
2
```

### Example 2

Input:

```text
0
```

Output:

```text
0
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- 0 is not counted.
- N equal to 0 prints 0.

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

- Read one integer inside the loop.
- Add 1 only when it is greater than 0.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/10-count-positive-inputs
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Factorial](../09-factorial/README.md) · Next: [Count Negative Inputs](../11-count-negative-inputs/README.md)
