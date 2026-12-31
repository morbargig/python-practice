# Predict str and int

Type Conversion · Predict the output · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.m01.tc.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict str(), float(), and int(). |
| Prerequisites | py.m01.tc.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print(str(8) + str(3))
print(float("2.5"))
print(int("2"))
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

- `str(8) + str(3)` joins text. It does not add the numbers.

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
python -m pytest practices/01-python-basics/04-type-conversion/exercises/05-predict-str-and-int
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [12 — Predict Text and a Number](../01-predict-text-and-number/README.md) · Next: [25 — Explain 83 and 11](../03-explain-text-and-number/README.md)
