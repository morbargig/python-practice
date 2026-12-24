# New Python Feature — return

## Feature

`return`

## Purpose

`return` gives a value back from a function. The caller can store that value or print it. `print` writes a line and gives back `None`.

## Minimal example

```python
def add(left, right):
    return left + right


result = add(2, 3)
print(result)
```

## Expected behavior

`add(2, 3)` gives back the integer `5`. The name `result` stores `5`. The last line prints `5`.

`print(result)` writes the line. The value that `print` gives back is `None`.

## Prerequisites

- Defining Functions (`py.m03.defining`)
- A parameter, taught on this subject page

## Common mistakes

- A function prints the answer and has no `return`. The caller receives `None`.
- A function returns the answer and the program never prints it, when the task asks for a printed line.
- `print` and `return` are treated as the same step.

## Documentation

[The return statement](https://docs.python.org/3/reference/simple_stmts.html#the-return-statement)

[print](https://docs.python.org/3/library/functions.html#print)

You can watch a call one line at a time in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).
