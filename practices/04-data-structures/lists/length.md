# New Python Feature — list length

## Feature

list length

## Purpose

The length of a list is how many elements it has. `len(numbers)` gives that number.

## Minimal example

```python
numbers = [5, 1, 8]
print(len(numbers))
print(len([]))
```

## Expected behavior

The first line prints `3`. The second line prints `0`.

The last index is `len(numbers) - 1`. For `[5, 1, 8]`, that index is `2`.

## Prerequisites

- For Loops (`py.m02.for-loops`)

## Common mistakes

- `len(numbers)` is used as the last index.
- The length is treated as an element.
- An empty list is treated as missing. Its length is `0`.

## Documentation

[Built-in function len](https://docs.python.org/3/library/functions.html#len)
