# New Python Feature — length

## Feature

length

## Purpose

The length of a string is how many characters it has. `len(text)` gives that number.

## Minimal example

```python
word = "code"
print(len(word))
print(len(""))
```

## Expected behavior

The first line prints `4`. The second line prints `0`.

The last index is `len(word) - 1`. For `"code"`, that index is `3`.

## Prerequisites

- Type Conversion (`py.m01.type-conversion`)

## Common mistakes

- `len(word)` is used as the last index.
- The length is treated as a character.
- An empty string is treated as missing. Its length is `0`.

## Documentation

[Built-in function len](https://docs.python.org/3/library/functions.html#len)
