# Predict Two Digits

Integer Division and Remainder · Predict the output · Easy

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.m01.id.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict // 10 and % 10 for a two-digit number. |
| Prerequisites | py.m01.id.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print(83 // 10)
print(83 % 10)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Work by hand before you run the shown program.

## Edge cases

- `// 10` drops the last digit. `% 10` keeps the last digit.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/12-predict-two-digits
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print the Last Digit](../11-print-the-last-digit/README.md) · Next: [Split Tens and Ones](../13-split-tens-and-ones/README.md)
