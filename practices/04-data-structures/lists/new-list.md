# New Python Feature — new list

## Feature

new list

## Purpose

When the task asks for new data, create a new list. The original list stays as it was. Changing the original list is a different action.

## Minimal example

```python
numbers = [5, 1, 8]
kept = []
for number in numbers:
    if number % 2 == 0:
        kept.append(number)
print(len(numbers))
print(len(kept))
print(kept[0])
```

## Expected behavior

The lines print `3`, then `1`, then `8`.

`numbers` still has three elements. `kept` is a new list.

A function can return a new list. The caller can print the returned values.

## Prerequisites

- For Loops (`py.m02.for-loops`)
- Parameters and Return (`py.m03.parameters`)

## Common mistakes

- The original list is changed when the task asks for a new list.
- The new list starts as a missing value instead of `[]`.
- The function prints the new list and returns nothing.

## Documentation

[Lists in the Python Tutorial](https://docs.python.org/3/tutorial/introduction.html#lists)
