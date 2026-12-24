# NotebookLM source — Lists

This is the spoken source for one subject. Use the same ideas as the lesson.

## Purpose

The student can create a list, read an element by index, walk the elements, count or total values, change the original list, and create a new list when the task asks for one.

## Objectives

- Create a list and read an element by index.
- Walk a list, count values, and total values.
- Change the original list, or create a new list, when the task asks for one of those.

## Explanation

A list stores elements in order. In the list 4, 7, 2, index 0 holds 4, and index 2 holds 2. The length is 3. The last index is 2, which is the length minus 1.

An element is not an index. The value 4 is not the number 0. An element is not a position.

A for loop can walk the elements. The loop variable can be the element itself, or it can be the index.

A list can change in place. The program can write a new value at an index, append one element, or pop the last element. A string cannot change in place.

Changing the original list is not the same as creating a new list. When the task asks for new data, start a new list and add the matching values. The original list stays as it was.

A function can take a list. It can return a count, or it can return a new list. Print and return stay different.

Teach the index tasks and the count tasks before the sum of even values and the count above the average. Lists depend on basic counters. They do not depend on Counting Algorithms.

Strings is published. That earlier work is useful. It is not a listed Lists prerequisite.

Hebrew: רשימה שומרת איברים. אינדקס הוא מספר המיקום. ערך אינו אינדקס.

## Worked example

```python
numbers = [5, 1, 8]
print(numbers[0])
print(len(numbers))
print(numbers[len(numbers) - 1])
```

The screen shows 5, then 3, then 8.

## Misconceptions

- The first element is at index 1. The first index is 0.
- The last index is the length. The last index is the length minus 1.
- An index and an element are the same thing. They are different.
- Changing the original list and creating a new list are the same action. They are different.
- A string can change in place like a list. A string cannot.

## Check

Ask what `[5, 1, 8][0]` is. Ask what the last index of `[5, 1, 8]` is. Ask how to keep the even values in a new list without changing the original list.

A correct check matches the printed elements and the printed length, including a one-element list and an empty list when the task allows it.
