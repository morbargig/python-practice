# 11 — Predict Two Printed Lines

Input and Output · Predict the output · Beginner

| | |
| --- | --- |
| Subject | Input and Output |
| Exercise ID | `py.l01.p01` |
| Activity | Predict the output |
| Difficulty | Beginner |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Read two print calls and predict both lines. |
| Prerequisites | py.l01.e01 |

## Task

Read this program. Do not copy it into `exercise.py`. Predict what it prints. Print only that output.

```python
print("Hello, Python")
print(2 + 3)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print the same lines the program would print. Do not print the program.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Work by hand before you run the shown program.
- Do not call input().

## Edge cases

- There are two lines. The second line is the sum, not the text 2 + 3.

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

- The first print writes text. The second print writes a number.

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
python -m pytest practices/01-python-basics/03-input-and-output/exercises/03-predict-two-lines
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [Fix a Quoted Number](../../../02-data-types/exercises/04-fix-a-quoted-number/README.md) · Next: [Predict a New Value](../../../01-variables/exercises/03-predict-a-new-value/README.md)
