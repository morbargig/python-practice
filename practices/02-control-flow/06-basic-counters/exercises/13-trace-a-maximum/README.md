# Trace a Maximum

| | |
| --- | --- |
| Exercise ID | `py.m02.cnt.t02` |
| Activity | Trace table |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Start the maximum at the first value, not at zero. |
| Prerequisites | py.m02.cnt.e09 |

## Task

The values are -4, then -1, then -7. The largest starts as the first value.

Print `largest = ...` after the start and after each later value. Then print `print = -1`.

A single value, -5, looks like this:

```text
largest = -5
print = -5
```

Do not start at 0. Zero is not one of the values.

## Input

There is no input. The values are -4, -1, and -7.

Do not call `input()`.

## Output

Print the trace lines in order.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
largest = -5
print = -5
```

### Example 2

Input:

The program reads no input.

Output:

```text
largest = 3
largest = 3
largest = 3
print = 3
```

## Restrictions

- Start from the first value.
- Do not use max().
- Do not use a list.

## Edge cases

- -1 replaces -4.
- -7 does not replace -1.
- 0 is never stored.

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

- Compare each new value with the stored largest.
- A smaller value leaves the stored value as it was.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/13-trace-a-maximum
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
