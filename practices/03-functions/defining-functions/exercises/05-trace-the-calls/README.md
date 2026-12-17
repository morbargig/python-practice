# Trace the Calls

| | |
| --- | --- |
| Exercise ID | `py.m03.def.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Write each call and the line that call prints. |
| Prerequisites | py.m03.def.e03 |

## Task

Trace this program by hand. Print the trace. Do not print only the final line.

```python
def print_a():
    print("A")


def print_b():
    print("B")


def main():
    print_a()
    print_b()
    print_a()
```

Use these two names in the trace: `call` and `printed`.

A shorter program that calls only `print_a` has this trace:

```text
call = print_a
printed = A
```

Your trace uses all three calls.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print two lines for each call: the function name, then the line that call prints.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
call = print_a
printed = A
```

### Example 2

Input:

The program reads no input.

Output:

```text
call = print_b
printed = B
```

## Restrictions

- Print the trace. Do not print only `A` and `B`.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- The second call is `print_b`, not another `print_a`.
- The third call is `print_a` again.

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

- Write `call` before you write what that call prints.
- Follow the calls inside `main`, from top to bottom.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/03-functions/defining-functions/exercises/05-trace-the-calls
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
