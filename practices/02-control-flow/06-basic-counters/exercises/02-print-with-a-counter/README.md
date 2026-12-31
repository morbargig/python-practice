# Print with a Counter

Basic Counters and Accumulators · Write code · Easy

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e01` |
| Activity | Write code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Update a counter without range(). |
| Prerequisites | py.m02.cnt.p01 |

## Task

Read N. Print the integers from 1 through N. If N is less than 1, print no lines. Use a counter variable and `while`. Do not use `for` or `range()`.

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
0
```

Output:

Print no lines.

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().
- Use a counter variable.

## Edge cases

- The counter must change.
- 0 does not enter the loop.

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

- Start the counter at 1.
- Add 1 after each print.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/02-print-with-a-counter
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Predict a Running Total](../01-predict-a-running-total/README.md) · Next: [Trace a Sum](../03-trace-a-sum/README.md)
