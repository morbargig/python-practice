# Sum of Even Numbers

Basic Counters and Accumulators · Write code · Intermediate

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e05` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Add only the values that match. |
| Prerequisites | py.m02.cnt.e04 |

## Task

Read N. Print the sum of the even integers from 1 through N. If there is no even integer, print 0.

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
7
```

Output:

```text
12
```

### Example 2

Input:

```text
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

- The empty sum is 0.
- 2 + 4 + 6 + 8 is 20.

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

- Start the total at 0.
- Add the number only when it is even.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/08-sum-of-even-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Count Divisible Values](../07-count-divisible-values/README.md) · Next: [Factorial](../09-factorial/README.md)
