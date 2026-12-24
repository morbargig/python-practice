# New Python Feature — string index

## Feature

string index

## Purpose

An index is the position number of a character. The first index is `0`. The last index is `len(text) - 1`.

## Minimal example

```python
word = "code"
print(word[0])
print(word[3])
```

## Expected behavior

`word[0]` prints `c`. `word[3]` prints `e`.

`0` and `3` are indexes. `c` and `e` are characters.

`word[4]` stops with an error, because `4` is not an index in `"code"`.

## Prerequisites

- Type Conversion (`py.m01.type-conversion`)
- For Loops (`py.m02.for-loops`)

## Common mistakes

- The last character is read with `word[len(word)]`.
- The first character is read with `word[1]`.
- An index is printed when the task asks for a character.

## Documentation

[Strings in the Python Tutorial](https://docs.python.org/3/tutorial/introduction.html#strings)
