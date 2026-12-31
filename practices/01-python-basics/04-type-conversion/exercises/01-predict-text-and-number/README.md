# 12 — Predict Text and a Number

Type Conversion · Predict the output · Easy

| | |
| --- | --- |
| Subject | Type Conversion |
| Exercise ID | `py.l01.p02` |
| Activity | Predict the output |
| Difficulty | Easy |
| Exam readiness | Not an official exam. Use: Practice. |
| Learning objective | See the difference between joining strings and adding integers. |
| Prerequisites | py.l01.e03 |

## Task

Read this program. Predict both lines. Print only that output.

```python
print("8" + "3")
print(int("8") + int("3"))
```

## Input

The program reads no input.

Do not call `input()`.

## Output

Print two lines.

Print only the result. Do not return it.

## Examples

No sample output is given for this task. Compute the output by hand. The task shows the program or the line labels.

## Restrictions

- Do not copy the program into exercise.py.

## Edge cases

- The quotes make the first values strings.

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

- A string joined to a string stays text. int() makes an integer before the add.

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
python -m pytest practices/01-python-basics/04-type-conversion/exercises/01-predict-text-and-number
```

A test failure shows the input, the expected output, and the output your program printed.

The study guide is [study-guide.md](../../../study-guide.md).

---

Previous: [03 — Add Two Numbers](../../../05-arithmetic/exercises/01-add-two-numbers/README.md) · Next: [Predict str and int](../05-predict-str-and-int/README.md)
