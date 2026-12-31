# Smallest of N Values

Basic Counters and Accumulators · Write code · Advanced

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e11` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Keep a running minimum from the first value. |
| Prerequisites | py.m02.cnt.e10 |

## Task

Read N, then N integers. N is at least 1. Print the smallest integer. Start from the first value. Do not start at 0. Do not use `min()`.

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
-2
5
5
```

Output:

```text
-2
```

### Example 2

Input:

```text
1
4
```

Output:

```text
4
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.

## Edge cases

- One value is the smallest.
- The smallest of a negative group is the farthest from zero.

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

- Use `<` to replace the stored value.
- Do not start at 0 when the values are positive.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/16-smallest-of-n-values
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Largest of N Values](../15-largest-of-n-values/README.md) · Next: [Statistics Until Zero](../17-statistics-until-zero/README.md)
