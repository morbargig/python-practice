# Predict a Space

Input and Output · Predict the output · Easy

| | |
| --- | --- |
| Subject | Input and Output |
| Exercise ID | `py.m01.io.p01` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Tell joined text from two printed values. |
| Prerequisites | py.m01.io.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print("cat" + "dog")
print("cat", "dog")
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

- `+` joins the words with no space. A comma in `print` puts one space between them.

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
python -m pytest practices/01-python-basics/03-input-and-output/exercises/05-predict-a-space
```

A test failure shows the input, the expected output, and the output your program printed.

The subject page is [README.md](../../README.md).

---

Previous: [Print Two Values](../04-print-two-values/README.md) · Next: [Read Two Lines](../06-read-two-lines/README.md)
