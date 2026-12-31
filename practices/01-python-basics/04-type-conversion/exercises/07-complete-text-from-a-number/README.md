# Complete Text from a Number

Type Conversion · Complete the code · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.m01.tc.c01` |
| Activity | Complete the code |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Turn an integer into text with str(). |
| Prerequisites | py.l01.w01 |

## Task

The number is already read into `count`. Print `count is ` and then the number as text.

Use `str()`. The input lines are already written.

## Input

One line. The line is a whole number. `exercise.py` already reads it.

## Output

Print one line. For input `4`, print `count is 4`.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

```text
4
```

Output:

```text
count is 4
```

### Example 2

Input:

```text
0
```

Output:

```text
count is 0
```

## Restrictions

- Do not read the input again.
- Use `str()` before you join the number to the text.

## Edge cases

- `0` is still printed.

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
python -m pytest practices/01-python-basics/04-type-conversion/exercises/07-complete-text-from-a-number
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Fix a Decimal Conversion](../06-fix-a-decimal/README.md) · Next: [Calculate Age Next Year](../../../01-variables/exercises/01-age-next-year/README.md)
