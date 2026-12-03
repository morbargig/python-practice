# NotebookLM source — Nested Loops

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns this subject and can explain the input, the steps, and the printed output.

## Objectives

- Put one loop inside another.
- Tell the outer pass from the inner pass.
- Count the steps of both loops.
- Print rows and pairs without storing them in a list.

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

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
