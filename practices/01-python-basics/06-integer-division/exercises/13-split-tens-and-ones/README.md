# Split Tens and Ones

Integer Division and Remainder · Write code · Intermediate

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.m01.id.e02` |
| Activity | Write code |
| Difficulty | Intermediate |
| Exam readiness | Not an official exam. Use: Lesson check. |
| Learning objective | Split a number below 100 into tens and ones. |
| Prerequisites | py.m01.id.e01 |

## Task

Read one whole number from 0 to 99. Print `tens` and how many tens it contains. Then print `ones` and the ones digit. Use one `print` for the name and the value. Do not join them with `+`.

## Input

One line. The line is the number.

Call `input()` with no message inside the parentheses.

## Output

Print two lines. `tens` is `number // 10`. `ones` is `number % 10`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
83
```

Output:

```text
tens 8
ones 3
```

### Example 2

Input:

```text
7
```

Output:

```text
tens 0
ones 7
```

## Restrictions

- Use `//` and `%`.
- Do not use a condition or a loop.

## Edge cases

- A number below 10 has 0 tens.
- `0` prints `tens 0` and `ones 0`.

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

## How to submit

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

---

Previous: [Predict Two Digits](../12-predict-two-digits/README.md) · Next: [17 — Trace 5000 Seconds](../06-trace-5000-seconds/README.md)
