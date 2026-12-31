# Trace Four Names

Python Basics · Trace table · Easy

| | |
| --- | --- |
| Subject | Data Types |
| Exercise ID | `py.m01.dt.t01` |
| Activity | Trace table |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Trace an integer, a float, a string, and a bool. |
| Prerequisites | py.m01.dt.e01 |

## Task

Trace this algorithm by hand.

1. Store `17` in `whole`.
2. Store `3.5` in `price`.
3. Store `Ada` in `name`.
4. Store `True` in `ready`.

Store each value in the name from the steps. Then print the four values, one per line. The check reads the names and their types.

A different group looks like this:

```python
whole = 1
price = 2.0
name = "Bo"
ready = False
print(whole)
print(price)
print(name)
print(ready)
```

## Input

There is no input.

Do not call `input()`.

## Output

Print the four values in the order of the steps. Do not print the type name. The check reads the type of each object.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand.

## Restrictions

- Print the trace. Do not print only the final value.

## Edge cases

- Print `Ada` without quote marks.
- Print `True` with a capital T.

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
python -m pytest practices/01-python-basics/02-data-types/exercises/03-trace-four-names
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Trace an Update](../../../01-variables/exercises/06-trace-an-update/README.md) · Next: [Explain a Clear Name](../../../01-variables/exercises/07-explain-a-clear-name/README.md)
