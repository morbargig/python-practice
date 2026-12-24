# Lists study guide

Read this page before the exercises.

## Learning objectives

- Create a list and read an element by index.
- Walk a list, count values, and total values.
- Change the original list, or create a new list, when the task asks for one of those.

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

A list stores elements in order. An index is the position number. The first index is `0`. An element is the value at that index.

```python
numbers = [4, 7, 2]
print(numbers[0])
print(len(numbers))
print(numbers[2])
```

`numbers[0]` prints `4`. `len(numbers)` prints `3`. `numbers[2]` prints `2`.

The last index is `len(numbers) - 1`. For `[4, 7, 2]`, that index is `2`.

A loop can walk every element:

```python
for number in numbers:
    print(number)
```

A loop can also walk every index:

```python
for index in range(len(numbers)):
    print(index, numbers[index])
```

A list can change in place:

```python
numbers[1] = 9
numbers.append(5)
numbers.pop()
```

A string cannot change in place. A list can.

Create a new list when the task asks for new data:

```python
kept = []
for number in numbers:
    if number % 2 == 0:
        kept.append(number)
```

The original list stays as it was.

A function can take a list:

```python
def first_value(numbers):
    return numbers[0]
```

Print writes a line. Return gives a value back.

## Diagram

```text
 index:    0  1  2
 element:  4  7  2
 length:   3
 last index: 2
```

## Visual tool

You can paste a short program into [Python Tutor](https://pythontutor.com/visualize.html#mode=edit) and step through it.

## Practice

Follow the study order on the [subject page](README.md). Teach the index tasks and the count tasks first. Then sum the even values. Then count values above the average. Do not sort. Do not use a later search algorithm.

Strings is published. A string index is useful earlier work. It is not a listed Lists prerequisite.

## עברית

רשימה שומרת איברים. אינדקס הוא מספר המיקום. האינדקס הראשון הוא 0. ערך אינו אינדקס. שינוי הרשימה המקורית אינו יצירת רשימה חדשה.
