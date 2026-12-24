# New Python Feature — return

This page is for the instructor demonstration. The published student page is [return](../../../practices/03-functions/02-parameters-and-return/return-value.md). Defining Functions does not ask students to use `return`.

## Feature

`return`

## Purpose

`return` gives a value back from a function. The caller can store that value or pass it on. `print` writes a line and gives back `None`.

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

Parameters and Return (`py.m03.parameters`) is the published subject that teaches this tool.

## Common mistakes

- A function prints the answer and has no `return`. The caller receives `None`.
- A function returns the answer and the program never prints it. The screen stays empty.
- `print` and `return` are treated as the same step.

## Documentation

[The return statement](https://docs.python.org/3/reference/simple_stmts.html#the-return-statement)

[print](https://docs.python.org/3/library/functions.html#print)

The demonstration checks a returned value with `assert`. Published exercises do not ask for `assert`. The statement is documented at [The assert statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement).

You can watch a call one line at a time in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).
