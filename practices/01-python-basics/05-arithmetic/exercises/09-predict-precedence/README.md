# Predict Precedence

Arithmetic Operators · Predict the output · Easy

| | |
| --- | --- |
| Subject | Arithmetic Operators |
| Exercise ID | `py.m01.ar.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | See that multiplication runs before addition. |
| Prerequisites | py.l01.e03 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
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

- `*` runs before `+`. Parentheses run first.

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
python -m pytest practices/01-python-basics/05-arithmetic/exercises/09-predict-precedence
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [20 — Fix an Item Cost](../06-debug-item-cost/README.md) · Next: [Add Then Multiply](../10-add-then-multiply/README.md)
