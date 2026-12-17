# Trace a Comparison

| | |
| --- | --- |
| Exercise ID | `py.m02.cmp.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write each name and each Boolean in a comparison. |
| Prerequisites | py.m02.cmp.e03 |

## Task

Trace this program by hand. Print one line each time a name gets a value.

```python
left = 6
right = 6
is_greater = left > right
is_equal = left == right
```

A shorter trace looks like this when `left` is 3 and `right` is 1:

```text
left = 3
right = 1
is_greater = True
is_equal = False
```

Your trace uses 6 and 6.

## Input

There is no input. The values are 6 and 6.

Do not call `input()`.

## Output

Print four lines. Use the same labels as the short trace.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
left = 3
right = 1
is_greater = True
is_equal = False
```

### Example 2

Input:

The program reads no input.

Output:

```text
left = 2
right = 9
is_greater = False
is_equal = False
```

## Restrictions

- Print the trace. Do not print only the final Boolean.
- Do not use a list.

## Edge cases

- Equal values make greater than False.
- Equal values make `==` True.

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

- Write a line when `left` is stored.
- Then write a line when `right` is stored.
- Then write each Boolean.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/01-comparisons/exercises/06-trace-a-comparison
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
