# Complete the Start Value

Basic Counters and Accumulators · Complete the code · Easy

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Start a sum at zero before the loop. |
| Prerequisites | py.m02.cnt.t01 |

## Task

Read N. Print the sum of the integers from 1 through N. If N is less than 1, print 0. Start the accumulator at 0. Do not use `sum()`.

```python
limit = int(input())
# Start total at 0 before the loop. Then add 1 through limit.
```

Complete the program. The starter already reads `limit`.

## Input

Line 1 is N.

`exercise.py` already reads that line. Do not call `input()` again.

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
10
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

- The empty sum is 0.
- The sum through 1 is 1.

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

- Give `total` the value 0 before any addition.
- Add each integer once.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/04-complete-the-start-value
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace a Sum](../03-trace-a-sum/README.md) · Next: [Sum from 1 to N](../05-sum-from-1-to-n/README.md)
