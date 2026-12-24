# Data Structures study guide

The subject pages are the teaching units. This page keeps the same terms and the same order.

| Subject | Status | Page |
| --- | --- | --- |
| Strings | implemented | [strings](strings/README.md) |
| Lists | implemented | [lists](lists/README.md) |
| Tuples | planned | Not written yet |
| Dictionaries | planned | Not written yet |
| Sets | planned | Not written yet |

Read this page before the exercises. Strings prints. It does not return a result. It does not use a list. Lists can print, and a Lists function can return a value.

## Nine steps for every problem

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

An edge case is an allowed input at a limit. A one-character string, an empty string, a one-element list, and an empty list are common edge cases.

## Strings

A string is text. A character is one letter, digit, space, or symbol. An index is the position number. The first index is `0`.

```python
word = "code"
print(word[0])
print(len(word))
print(word[len(word) - 1])
```

This program prints `c`, then `4`, then `e`.

A loop can walk the characters. A new string can be built with `+`. The original string stays as it was.

Hebrew: מחרוזת היא טקסט. אינדקס הוא מספר המיקום. ערך אינו אינדקס.

## Lists

A list stores elements in order. An index is the position number. The first index is `0`. An element is the value at that index.

```python
numbers = [4, 7, 2]
print(numbers[0])
print(len(numbers))
print(numbers[len(numbers) - 1])
```

This program prints `4`, then `3`, then `2`.

A loop can walk the elements. A list can change in place. A new list can keep some values and leave the original list as it was.

Hebrew: רשימה שומרת איברים. אינדקס הוא מספר המיקום. ערך אינו אינדקס. שינוי הרשימה המקורית אינו יצירת רשימה חדשה.
