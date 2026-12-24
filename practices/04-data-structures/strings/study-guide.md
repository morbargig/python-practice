# Strings study guide

Read this page before the exercises.

## Learning objectives

- Read one character from a string.
- Walk the characters with a loop.
- Build a new string when the task asks for one.

## Nine steps for every problem

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm. An algorithm is the steps that turn the input into the output.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

## Idea

A string is text. A character is one letter, digit, space, or symbol in that text. An index is the position number. The first index is `0`.

```python
word = "code"
print(word[0])
print(len(word))
print(word[3])
```

`word[0]` prints `c`. `len(word)` prints `4`. `word[3]` prints `e`.

The last index is `len(word) - 1`. For `"code"`, that index is `3`.

A loop can walk every character:

```python
for character in word:
    print(character)
```

A loop can also walk every index:

```python
for index in range(len(word)):
    print(index, word[index])
```

A string cannot be changed in place. Build a new string when the task asks for new text:

```python
built = ""
for character in word:
    built = built + character
```

`+` joins two strings.

## Diagram

```text
 index:     0  1  2  3
 character: c  o  d  e
 length:    4
 last index: 3
```

## Visual tool

You can paste a short program into [Python Tutor](https://pythontutor.com/visualize.html#mode=edit) and step through it.

## Practice

Follow the study order on the [subject page](README.md). This subject prints. It does not return a result. It does not use a list. It does not reverse a string with a slice.

## עברית

מחרוזת היא טקסט. תו הוא אות, ספרה, רווח או סימן אחד. אינדקס הוא מספר המיקום. האינדקס הראשון הוא 0. ערך אינו אינדקס.
