# Trace a Sum

| | |
| --- | --- |
| Exercise ID | `py.m02.cnt.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write the accumulator after each update. |
| Prerequisites | py.m02.cnt.e01 |

## Task

Trace the sum of 1, 2, and 3. The total starts at 0.

Print `total = ...` after the start and after each addition. Then print `print = 6`.

The sum of 1 and 2 looks like this:

```text
total = 0
total = 1
total = 3
print = 3
```

Your trace adds 3 as well.

## Input

There is no input. The values are 1, 2, and 3.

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
total = 0
total = 1
total = 3
print = 3
```

### Example 2

Input:

The program reads no input.

Output:

```text
total = 0
total = 1
print = 1
```

## Restrictions

- Print every update.
- Do not use sum().
- Do not use a list.

## Edge cases

- The first stored total is 0.
- The last total is 6.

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

- Add one value at a time.
- Do not skip the start value.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/06-basic-counters/exercises/03-trace-a-sum
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
