# Nested Loops

Nested Loops · implemented

Subject id: `py.m02.nested-loops`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Put one loop inside another.
- Tell the outer pass from the inner pass.
- Count the steps of both loops.
- Print rows and pairs without storing them in a list.

## Prerequisites

For Loops, subject `py.m02.for-loops`.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

A nested loop has an outer loop and an inner loop. The inner loop runs all of its passes before the outer loop moves on.

```python
for row in range(1, 3):
    line = ""
    for _col in range(1, 4):
        line = line + "*"
    print(line)
```

This prints two rows of three stars. The row changes slowly. The column changes quickly.

The same shape prints coordinates. Row and column are two independent loop variables. Later matrix tasks use that walk. This subject does not use a list or a matrix.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.nest.p01` | predict-output | Easy | [Predict Nested Output](exercises/01-predict-nested-output/README.md) |
| `py.m02.nest.e01` | write-code | Easy | [Rectangle of Stars](exercises/02-rectangle-of-stars/README.md) |
| `py.m02.nest.e02` | write-code | Easy | [Square of Numbers](exercises/03-square-of-numbers/README.md) |
| `py.m02.nest.t01` | trace-table | Easy | [Trace Outer and Inner](exercises/04-trace-outer-and-inner/README.md) |
| `py.m02.nest.c01` | complete-code | Easy | [Complete the Inner Loop](exercises/05-complete-the-inner-loop/README.md) |
| `py.m02.nest.e03` | write-code | Intermediate | [Increasing Triangle](exercises/06-increasing-triangle/README.md) |
| `py.m02.nest.e04` | write-code | Intermediate | [Decreasing Triangle](exercises/07-decreasing-triangle/README.md) |
| `py.m02.nest.e05` | write-code | Intermediate | [Multiplication Grid](exercises/08-multiplication-grid/README.md) |
| `py.m02.nest.e06` | write-code | Intermediate | [All Number Pairs](exercises/09-all-number-pairs/README.md) |
| `py.m02.nest.e07` | write-code | Intermediate | [Print Coordinates](exercises/10-print-coordinates/README.md) |
| `py.m02.nest.w01` | explain | Easy | [Explain Outer and Inner](exercises/11-explain-outer-and-inner/README.md) |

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

Print the result. Do not return it. The inner loop finishes before the outer loop takes its next value. Do not store the rows in a list.
