# Comparisons

Comparisons · implemented

Subject id: `py.m02.comparisons`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Compare two values.
- Keep greater-than different from greater-than-or-equal.
- Choose the comparison the problem states.
- Read a Boolean result: True or False.
- Use ==, !=, >, <, >=, and <=.

## Prerequisites

Arithmetic operators, subject `py.m01.arithmetic`. Boolean values come from Data Types.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

A comparison asks a question about two values. The answer is a Boolean: `True` or `False`.

```python
print(5 > 2)
print(5 < 2)
print(4 == 4)
print(4 != 4)
print(3 >= 3)
print(3 <= 2)
```

`>` means greater than. An equal value is not greater. `>=` means greater than or equal to. `==` tests equal values. One `=` stores a value. It does not compare.

This subject prints the Boolean. It does not choose a branch yet. `if` comes in the next subject.

A value inside a range needs two comparisons and `and`. That waits until Conditions.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.cmp.p01` | predict-output | Beginner | [Predict Comparison Results](exercises/01-predict-comparison-results/README.md) |
| `py.m02.cmp.e04` | write-code | Beginner | [Check Zero](exercises/02-check-zero/README.md) |
| `py.m02.cmp.e01` | write-code | Easy | [Compare Two Numbers](exercises/03-compare-two-numbers/README.md) |
| `py.m02.cmp.e02` | write-code | Easy | [Check Equal Values](exercises/04-check-equal-values/README.md) |
| `py.m02.cmp.e03` | write-code | Easy | [Check a Positive Number](exercises/05-check-a-positive-number/README.md) |
| `py.m02.cmp.t01` | trace-table | Easy | [Trace a Comparison](exercises/06-trace-a-comparison/README.md) |
| `py.m02.cmp.c01` | complete-code | Easy | [Complete a Comparison](exercises/07-complete-a-comparison/README.md) |
| `py.m02.cmp.d01` | debug | Easy | [Fix a Comparison](exercises/08-fix-a-comparison/README.md) |
| `py.m02.cmp.w01` | explain | Easy | [Explain Greater Than](exercises/09-explain-greater-than/README.md) |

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

Print the result. Do not return it. Do not use a condition. Print the Boolean value.
