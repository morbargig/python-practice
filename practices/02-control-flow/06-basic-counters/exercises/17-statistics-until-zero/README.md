# Statistics Until Zero

Basic Counters and Accumulators · Write code · Advanced

| | |
| --- | --- |
| Subject | Basic Counters and Accumulators |
| Exercise ID | `py.m02.cnt.e12` |
| Activity | Write code |
| Difficulty | Advanced |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Update count, sum, minimum, and maximum until a sentinel. |
| Prerequisites | py.m02.cnt.e11 |

## Task

Read integers until you read 0. Do not count 0. Do not store the integers in a list.

Print four lines:

1. How many integers you read before 0.
2. Their sum.
3. The smallest, or `none` when there were no integers.
4. The largest, or `none` when there were no integers.

If the first integer is 0, the count is 0, the sum is 0, and both ends are `none`.

## Input

One integer per line. The last integer is 0.

Call `input()` with no message inside the parentheses.

## Output

Print four lines: `count`, `sum`, `smallest`, and `largest`. Use one `print` for the name and the value. The comma between them adds one space. Do not join them with `+`. When there is no smallest or largest, print the word `none`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
-1
0
```

Output:

```text
count 2
sum 3
smallest -1
largest 4
```

### Example 2

Input:

```text
0
```

Output:

```text
count 0
sum 0
smallest none
largest none
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().
- Do not use sum(), min(), or max().

## Edge cases

- The sentinel is not included.
- An empty group has no minimum or maximum.
- The minimum can be negative.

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

- Read the first integer before the loop, or test it at the start of the loop.
- Update the ends only when a real value arrives.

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
python -m pytest practices/02-control-flow/06-basic-counters/exercises/17-statistics-until-zero
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Smallest of N Values](../16-smallest-of-n-values/README.md) · Next: [Explain the Maximum Start](../18-explain-the-maximum-start/README.md)
