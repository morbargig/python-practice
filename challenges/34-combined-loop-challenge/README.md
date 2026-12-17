# Combined Loop Challenge

| | |
| --- | --- |
| Exercise ID | `py.m02.m06` |
| Activity | Combined challenge |
| Difficulty | Challenge |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Update several counters from one sentinel loop. |
| Prerequisites | py.m02.m05 |

## Task

Read integers until you read 0. Do not count 0.

Print four lines:

1. How many integers came before 0.
2. How many of those integers are even. A negative even integer counts.
3. Their sum.
4. The largest, or `none` when there were no integers.

If the first integer is 0, print 0, 0, 0, and `none`.

## Input

One integer per line. The last integer is 0.

Call `input()` with no message inside the parentheses.

## Output

Print count, even count, sum, and largest.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
2
3
-4
0
```

Output:

```text
3
2
1
3
```

### Example 2

Input:

```text
0
```

Output:

```text
0
0
0
none
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().
- Do not use sum(), min(), or max().

## Edge cases

- -2 is even.
- An empty group has no largest.
- The largest of a negative group is negative.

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

- Keep a count, an even count, a sum, and a largest.
- Update them before you read the next integer.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest challenges/34-combined-loop-challenge
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).
