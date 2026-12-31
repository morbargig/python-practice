# Factorial

Basic Counters and Accumulators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e06` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Multiply a running product. |
| Prerequisites | py.m02.cnt.e05 |

## Task

Read N. N is greater than or equal to 0. Print N factorial. The factorial of 0 is 1. The factorial of 1 is 1. Multiply the running product yourself.

## Input

Line 1 is N.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
24
```

### Example 2

Input:

```text
0
```

Output:

```text
1
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Do not use sum(), min(), or max().
- Do not use math.
- Do not call math.factorial.

## Edge cases

- 0 factorial is 1.
- 1 factorial is 1.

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

- Start the product at 1.
- An empty multiplication still leaves 1.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/09-factorial
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Sum of Even Numbers](../08-sum-of-even-numbers/README.md) · Next: [Count Positive Inputs](../10-count-positive-inputs/README.md)
