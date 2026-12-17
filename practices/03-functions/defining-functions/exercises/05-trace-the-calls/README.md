# Trace the Calls

| | |
| --- | --- |
| Exercise ID | `py.m03.def.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Store each call name and print the line that call prints. |
| Prerequisites | py.m03.def.e03 |

## Task

Trace this program by hand. Use the name `called`. Print the line from each call. The check reads each value stored in `called`. Do not call `locals()`.

```python
def print_a():
    print("A")


def print_b():
    print("B")


def main():
    called = "print_a"
    print_a()
    called = "print_b"
    print_b()
    called = "print_a"
    print_a()


if __name__ == "__main__":
    main()
```

A shorter program that calls only `print_a` prints:

```text
A
```

Your trace uses all three calls.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print one line for each call: `A`, then `B`, then `A`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
A
```

### Example 2

Input:

The program reads no input.

Output:

```text
B
B
```

## Restrictions

- Print each call's line. Do not print only the last line.
- Store `called` in `main` before each call.
- Do not pass a value into a function. The parentheses stay empty.
- Do not use a list.
- Do not add a library.
- Do not return a value.

## Edge cases

- The second value stored in `called` is `print_b`.
- The third value stored in `called` is `print_a`.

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

- Store `called` before the call.
- The function prints the letter. `main` stores the name.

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
