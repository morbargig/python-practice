# Arithmetic Operators

Arithmetic Operators · implemented

Subject id: `py.m01.arithmetic`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Add, subtract, multiply, and divide.
- See that * and / run before + and -.
- Use parentheses to change that order.
- See that / can produce a float.
- Print an average with two digits when the task asks for them.

## Prerequisites

- [Type Conversion](../04-type-conversion/README.md)

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Note

Whole groups and leftovers are the next subject.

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.e03` | write-code | Easy | [Add Two Numbers](exercises/01-add-two-numbers/README.md) |
| `py.l01.e05` | write-code | Easy | [Calculate Rectangle Area](exercises/02-rectangle-area/README.md) |
| `py.l01.e06` | write-code | Easy | [Convert Minutes to Seconds](exercises/03-minutes-to-seconds/README.md) |
| `py.l01.e08` | write-code | Intermediate | [Calculate a Shopping Bill](exercises/04-shopping-bill/README.md) |
| `py.l01.e09` | write-code | Intermediate | [Calculate an Average](exercises/05-calculate-an-average/README.md) |
| `py.l01.d02` | debug | Easy | [Fix an Item Cost](exercises/06-debug-item-cost/README.md) |
| `py.l01.c01` | complete-code | Easy | [Complete the Difference](exercises/07-complete-difference/README.md) |
| `py.l01.c02` | complete-code | Easy | [Complete One Item Cost](exercises/08-complete-one-item/README.md) |
| `py.m01.ar.p01` | predict-output | Easy | [Predict Precedence](exercises/09-predict-precedence/README.md) |
| `py.m01.ar.e01` | write-code | Intermediate | [Add Then Multiply](exercises/10-add-then-multiply/README.md) |
| `py.m01.ar.t01` | trace-table | Easy | [Trace a Two-Step Cost](exercises/11-trace-a-two-step-cost/README.md) |

## Materials

| Material | File |
| --- | --- |
| Gamma source | [presentation-outline.md](presentation-outline.md) |
| NotebookLM source | [notebooklm-source.md](notebooklm-source.md) |
| Classroom text | [classroom.md](classroom.md) |
| Combined study guide | [study guide](../study-guide.md) |

## How to work

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Print the result. Do not return it. Do not use a loop or a list.
