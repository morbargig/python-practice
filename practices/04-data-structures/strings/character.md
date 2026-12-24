# New Python Feature — character

## Feature

character

## Purpose

A character is one letter, digit, space, or symbol in a string. Python has no separate character type. One character is a string of length 1.

## Minimal example

```python
word = "code"
print(word[0])
print(word[1])
```

## Expected behavior

The first line prints `c`. The second line prints `o`.

`word[0]` is a character. `0` is an index. They are different.

## Prerequisites

- Type Conversion (`py.m01.type-conversion`)
- For Loops (`py.m02.for-loops`)

## Common mistakes

- The index is printed instead of the character.
- The first character is read with index `1`.
- A character is treated as a number.

## Documentation

[Strings in the Python Tutorial](https://docs.python.org/3/tutorial/introduction.html#strings)

You can watch a short program one line at a time in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).
