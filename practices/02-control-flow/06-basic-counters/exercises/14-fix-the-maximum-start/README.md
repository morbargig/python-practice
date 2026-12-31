# Fix the Maximum Start

Basic Counters and Accumulators · Find and fix a bug · Advanced

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.d01` |
| Activity | Find and fix a bug |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Initialize a maximum so negative values can win. |
| Prerequisites | py.m02.cnt.t02 |

## Task

Read N, then N integers. N is at least 1. Print the largest integer. The program in `buggy.py` starts the largest at 0, so an all-negative group prints 0.

Read `buggy.py`. Write the fixed program in `exercise.py`.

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
3
-5
-1
-3
```

Output:

```text
-1
```

### Example 2

Input:

```text
1
-4
```

Output:

```text
-4
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- The largest negative is still negative.
- 0 can be the largest when the other values are negative.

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

- Start with the first value you read.
- Then compare the rest.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/14-fix-the-maximum-start
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Maximum](../13-trace-a-maximum/README.md) · Next: [Largest of N Values](../15-largest-of-n-values/README.md)
