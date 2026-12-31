# 13 — Predict Three Divisions

Integer Division and Remainder · Predict the output · Easy

| | |
| --- | --- |
| Subject | Integer Division and Remainder |
| Exercise ID | `py.l01.p03` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | Predict / , // , and % on the same two integers. |
| Prerequisites | The study guide section on arithmetic. |

## Task

Read this program. Predict the three lines.

```python
print(7 / 2)
print(7 // 2)
print(7 % 2)
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print three lines. `/` can print a float.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Do not copy the program into exercise.py.

## Edge cases

- `/` is not the same as `//`. Equal is not part of this task.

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

- `/` can leave a fraction. `//` keeps whole groups. `%` keeps what is left.
- Equal is not part of this task.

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
python -m pytest practices/01-python-basics/06-integer-division/exercises/03-predict-three-divisions
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [08 — Calculate a Shopping Bill](../../../05-arithmetic/exercises/04-shopping-bill/README.md) · Next: [24 — Complete Groups and Leftover](../09-complete-groups/README.md)
