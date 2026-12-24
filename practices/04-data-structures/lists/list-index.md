# New Python Feature — list index

## Feature

list index

## Purpose

An index is the position number of an element. The first index is `0`. The last index is `len(numbers) - 1`.

## Minimal example

```python
numbers = [5, 1, 8]
print(numbers[0])
print(numbers[2])
```

## Expected behavior

`numbers[0]` prints `5`. `numbers[2]` prints `8`.

`0` and `2` are indexes. `5` and `8` are elements.

`numbers[3]` stops with an error, because `3` is not an index in `[5, 1, 8]`.

## Prerequisites

- For Loops (`py.m02.for-loops`)

## Common mistakes

- The last element is read with `numbers[len(numbers)]`.
- The first element is read with `numbers[1]`.
- An index is printed when the task asks for an element.

## Documentation

[Lists in the Python Tutorial](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
