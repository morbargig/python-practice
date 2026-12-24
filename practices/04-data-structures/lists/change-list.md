# New Python Feature — change a list

## Feature

change a list

## Purpose

A list can change in place. The program can write a new value at an index, add one element at the end, or remove the last element.

## Minimal example

```python
numbers = [5, 1, 8]
numbers[1] = 4
numbers.append(6)
print(numbers[1])
print(len(numbers))
numbers.pop()
print(len(numbers))
```

## Expected behavior

The lines print `4`, then `4`, then `3`.

`numbers[1] = 4` changes the original list. `append` adds one element. `pop()` removes the last element.

A string cannot change in place. `word[0] = "C"` stops with an error.

## Prerequisites

- For Loops (`py.m02.for-loops`)

## Common mistakes

- A new list is created when the task asks to change the original list.
- `append` is used, and the old length is still used as the last index.
- `pop` is called on an empty list.

## Documentation

[More on lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)
