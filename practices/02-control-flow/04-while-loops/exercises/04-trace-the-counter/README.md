# Trace the Counter

| | |
| --- | --- |
| Exercise ID | `py.m02.while.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Show the counter after the update that ends the loop. |
| Prerequisites | py.m02.while.e02 |

## Task

Trace this loop. Include the update that makes the condition false.

```python
number = 1
while number <= 3:
    print(number)
    number = number + 1
```

Print a line for each new value of `number`, and a line for each printed value. Include the stored value that makes the condition false. That value is not printed.

A loop that stops at 2 looks like this:

```text
number = 1
print = 1
number = 2
print = 2
number = 3
```

## Input

There is no input.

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
number = 1
print = 1
number = 2
print = 2
number = 3
```

### Example 2

Input:

The program reads no input.

Output:

```text
number = 2
print = 2
number = 1
print = 1
number = 0
```

## Restrictions

- Print the trace, including the last update.
- Do not use a list.

## Edge cases

- The last stored value makes the condition false.
- That value is not printed.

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

- The print uses the value before the update.
- The next line stores the new value.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/04-while-loops/exercises/04-trace-the-counter
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
