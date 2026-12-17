# Split Tens and Ones

| | |
| --- | --- |
| Exercise ID | `py.m01.id.e02` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Split a number below 100 into tens and ones. |
| Prerequisites | py.m01.id.e01 |

## Task

Read one whole number from 0 to 99. Print how many tens it contains, then the ones digit. Put one space between them.

## Input

One line. The line is the number.

Call `input()` with no message inside the parentheses.

## Output

Print two integers on one line. The first is `number // 10`. The second is `number % 10`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
83
```

Output:

```text
8 3
```

### Example 2

Input:

```text
7
```

Output:

```text
0 7
```

## Restrictions

- Use `//` and `%`.
- Do not use a condition or a loop.

## Edge cases

- A number below 10 has 0 tens.
- `0` prints `0 0`.

## Steps

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Starter

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/01-python-basics/06-integer-division/exercises/13-split-tens-and-ones
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).
