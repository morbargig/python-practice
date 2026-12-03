# Arithmetic Operators

Subject id: `py.m01.arithmetic`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Add, subtract, multiply, and divide.
- See that / can produce a float.
- Print an average with two digits when the task asks for them.

## Prerequisites

- [Type Conversion](../type-conversion/README.md)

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.e03` | write-code | Easy | [Add Two Numbers](exercises/03-add-two-numbers/README.md) |
| `py.l01.e05` | write-code | Easy | [Calculate Rectangle Area](exercises/05-rectangle-area/README.md) |
| `py.l01.e06` | write-code | Easy | [Convert Minutes to Seconds](exercises/06-minutes-to-seconds/README.md) |
| `py.l01.e08` | write-code | Intermediate | [Calculate a Shopping Bill](exercises/08-shopping-bill/README.md) |
| `py.l01.e09` | write-code | Intermediate | [Calculate an Average](exercises/09-calculate-an-average/README.md) |
| `py.l01.d02` | debug | Easy | [Fix an Item Cost](exercises/20-debug-item-cost/README.md) |
| `py.l01.c01` | complete-code | Easy | [Complete the Difference](exercises/22-complete-difference/README.md) |
| `py.l01.c02` | complete-code | Easy | [Complete One Item Cost](exercises/23-complete-one-item/README.md) |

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
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Print the result. Do not return it. Do not use a loop or a list.
