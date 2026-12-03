# Matrix diagram

Use this form when a lesson teaches a matrix. Lesson 01 does not use it.

Show the row index, the column index, and the value.

```text
           column 0    column 1    column 2
row 0         1           2           3
row 1         4           5           6
```

The first row index is 0. The first column index is 0.

A row is horizontal. A column is vertical.

## One cell

The cell at row 0, column 1 has the value 2.

## Adjacent cells

Adjacent means sharing a side.

Neighbors of row 0, column 1:

```text
left   row 0 column 0    value 1
right  row 0 column 2    value 3
down   row 1 column 1    value 5
```

There is no cell above row 0. A diagonal cell is not adjacent unless the task says so.

## Traversal

Say the direction in words and in a second diagram.

Row by row, from left to right:

```text
(0, 0) -> (0, 1) -> (0, 2) -> (1, 0) -> (1, 1) -> (1, 2)
```

## Input and output

Show the original matrix and the new matrix when the task builds new data.

```text
Original          New
1  2  3           ...
4  5  6           ...
```

If the task changes the original matrix, say that. If the task creates new data, say that the original matrix stays as it was.
