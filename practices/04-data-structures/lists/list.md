# New Python Feature — list

## Feature

list

## Purpose

A list stores elements in order. The program can read one element, walk every element, or change the list.

## Minimal example

```python
numbers = [5, 1, 8]
print(numbers[0])
print(len(numbers))
```

## Expected behavior

The first line prints `5`. The second line prints `3`.

`numbers[0]` is an element. `0` is an index. They are different.

An empty list is `[]`. Its length is `0`.

## Prerequisites

- For Loops (`py.m02.for-loops`)
- Basic Counters and Accumulators (`py.m02.basic-counters`)

## Common mistakes

- The first element is read with index `1`.
- The index is printed when the task asks for an element.
- A string is treated as a list that can change in place.

## Documentation

[Lists in the Python Tutorial](https://docs.python.org/3/tutorial/introduction.html#lists)

You can watch a short program one line at a time in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).
