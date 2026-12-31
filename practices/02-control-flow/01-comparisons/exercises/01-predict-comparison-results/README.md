# Predict Comparison Results

Control Flow · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Comparisons |
| Exercise ID | `py.m02.cmp.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict True or False for each comparison. |
| Prerequisites | py.m01.arithmetic |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print(8 > 8)
print(8 >= 8)
print(3 < 5)
print(3 <= 3)
print(4 == 5)
print(4 != 5)
```

Greater than does not include an equal value. Greater than or equal to does include it. `==` tests equal values. `!=` tests values that are not equal.

Two shorter checks, so you can see the shape. They are not the program above.

`print(5 > 2)` prints `True`.

`print(1 == 1)` then `print(1 != 1)` prints `True` and then `False`.

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print.

Print only the result. Do not return it.

## Examples

### Example 1

Input:

The program reads no input.

Output:

```text
False
True
True
True
False
True
```

### Example 2

Input:

The program reads no input.

A program that only prints `5 > 2` prints:

```text
True
```

That is not the output of this exercise.

## Restrictions

- Work by hand before you run the shown program.
- Do not use a list.

## Edge cases

- `8 > 8` is False.
- `8 >= 8` is True.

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

<details>
<summary>Show a hint</summary>

- Write one Boolean on each line.
- `==` is a comparison. `=` stores a value.

</details>

## How to submit

Write the program in `exercise.py`. The unfinished function raises `NotImplementedError`.

Run the program from this folder:

```bash
python exercise.py
```

## Test

From the repository root:

```bash
python -m pytest practices/02-control-flow/01-comparisons/exercises/01-predict-comparison-results
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: Start · Next: [Check Zero](../02-check-zero/README.md)
