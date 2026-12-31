# Count Divisible Values

Basic Counters and Accumulators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e04` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count matches across an inclusive range. |
| Prerequisites | py.m02.cnt.e03 |

## Task

Read start, stop, and a divisor. The divisor is not zero. Count how many integers from start through stop are divisible by the divisor. Include both ends. If start is greater than stop, print 0. Zero is divisible by every non-zero divisor.

## Input

Line 1 is start. Line 2 is stop. Line 3 is the divisor.

Call `input()` with no message inside the parentheses.

## Output

Print one integer.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
1
10
3
```

Output:

```text
3
```

### Example 2

Input:

```text
5
1
1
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

- 0 counts when it is inside the range.
- A reversed range counts 0.
- Negative values can be divisible.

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

- Visit every integer from start through stop.
- A remainder of 0 means divisible.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/07-count-divisible-values
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Count Even Numbers](../06-count-even-numbers/README.md) · Next: [Sum of Even Numbers](../08-sum-of-even-numbers/README.md)
