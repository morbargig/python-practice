# NotebookLM source — Arithmetic Operators

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns arithmetic operators and can explain the input, the steps, and the printed output.

## Objectives

- Add, subtract, multiply, and divide.
- See that * and / run before + and -.
- Use parentheses to change that order.
- See that / can produce a float.
- Print an average with two digits when the task asks for them.

## Explanation

| Sign | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | add | `8 + 3` | `11` |
| `-` | subtract | `10 - 3` | `7` |
| `*` | multiply | `4 * 6` | `24` |
| `/` | divide | `7 / 2` | `3.5` |

`/` gives a float. This subject does not use `//` or `%`.

The average of three numbers is their sum divided by 3.

```python
average = (4 + 5 + 6) / 3
print(f"{average:.2f}")
```

The output is `5.00`. Use the `.2f` form only when the task asks for two digits.

`*` and `/` run before `+` and `-`. `2 + 3 * 4` is 14. Parentheses run first. `(2 + 3) * 4` is 20.

When a task has more than one step, write each step on its own line. Trace the numbers by hand before you run the program.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
