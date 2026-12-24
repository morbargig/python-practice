# New Python Feature — new string

## Feature

new string

## Purpose

A string cannot be changed in place. When the task asks for different text, build a new string. The original string stays as it was.

## Minimal example

```python
word = "code"
built = ""
for character in word:
    built = built + character
print(word)
print(built)
```

## Expected behavior

Both lines print `code`. `word` did not change. `built` is a new string.

`+` joins two strings. It does not add numbers when both values are strings.

## Prerequisites

- For Loops (`py.m02.for-loops`)

## Common mistakes

- The program tries to change one character in the original string.
- The new string starts as a missing value instead of `""`.
- A list is used to collect characters. This subject does not use a list.

## Documentation

[Strings in the Python Tutorial](https://docs.python.org/3/tutorial/introduction.html#strings)
