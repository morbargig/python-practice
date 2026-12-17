# Positive and Negative Numbers

| | |
| --- | --- |
| Exercise ID | `py.m02.m02` |
| Activity | Combined challenge |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Count two kinds of values until a sentinel. |
| Prerequisites | py.m02.m01 |

## Task

Read integers until you read 0. Print two lines: how many values were greater than zero, then how many were less than zero. Do not count 0. If the first value is 0, print 0 and then 0.

## Input

One integer per line. The last integer is 0.

Call `input()` with no message inside the parentheses.

## Output

Print the positive count, then the negative count.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
3
-1
0
```

Output:

```text
1
1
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
```

## Restrictions

- Do not use a list.
- Do not add a library.
- Use while.
- Do not use for or range().
- Do not use a list.

## Edge cases

- Zero stops the loop and is not counted.
- An immediate zero prints two zeros.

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

- Keep two counters.
- Test greater than zero and less than zero separately.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest challenges/30-positive-and-negative-numbers
```

A test failure shows the input, the expected output, and the output your program printed.

The module page is [Control Flow](../../practices/02-control-flow/README.md).
