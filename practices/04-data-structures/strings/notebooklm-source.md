# NotebookLM source — Strings

This is the spoken source for one subject. Use the same ideas as the lesson.

## Purpose

The student can read one character from a string, walk the characters with a loop, and build a new string when the task asks for one.

## Objectives

- Read one character from a string.
- Walk the characters with a loop.
- Build a new string when the task asks for one.

## Explanation

A string is text. Each letter, digit, space, or symbol in that text is a character. Python has no separate character type. One character is a string of length 1.

An index is the position number. The first index is 0. In the word code, index 0 holds c, and index 3 holds e. The length is 4. The last index is 3, which is the length minus 1.

A character is not an index. The value c is not the number 0.

A for loop can walk the characters. The loop variable can be the character itself, or it can be the index.

A string cannot be changed in place. When the task asks for different text, the program builds a new string. It starts with empty text and adds one character at a time. The original string stays as it was.

This subject prints. It does not return a result. It does not use a list. It does not reverse a string with a slice.

Hebrew: מחרוזת היא טקסט. אינדקס הוא מספר המיקום. ערך אינו אינדקס.

## Worked example

```python
word = "code"
print(word[0])
print(len(word))
print(word[len(word) - 1])
```

The screen shows c, then 4, then e.

## Misconceptions

- The first character is at index 1. The first index is 0.
- The last index is the length. The last index is the length minus 1.
- An index and a character are the same thing. They are different.
- A string can be changed in place. A new string is built instead.
- A list is needed to walk a string. A for loop can walk the characters.

## Check

Ask what `"code"[0]` is. Ask what the last index of `"code"` is. Ask how to build a new string that keeps the original word unchanged.

A correct check matches the printed characters and the printed length, including a one-character word and an empty string when the task allows it.
