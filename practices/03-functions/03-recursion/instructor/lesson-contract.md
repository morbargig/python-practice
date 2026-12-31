# Recursion lesson contract

This page is the source of truth for the Recursion lesson. GitHub, Gamma, and NotebookLM use the same code, the same names, and the same outputs.

Subject id: `py.m14.recursion`.

This lesson is unofficial practice. It is not an official Mahat examination.

## 1. Title and learning objectives

Title: Recursion

- Write a function that calls itself.
- Write the base case and the recursive case.
- Trace recursive countdown calls.
- Return a value from recursive summation.
- Trace factorial in a table.
- Walk a list with recursion and an index.
- Name common recursion mistakes.
- Compare recursion with a loop, and name the time and auxiliary space of these first functions.
- Trace `mystery(246)` and return the digit sum.

## 2. Prerequisites

- Parameters and Return (`py.m03.parameters`)
- For Loops (`py.m02.for-loops`)
- While Loops (`py.m02.while-loops`)
- Lists (`py.m04.lists`)

The first three exercises use numbers. The last three exercises use lists.

## 3. Exact Python code

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

```python
def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)
```

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

Print and return stay different. `countdown` prints. `sum_to_n`, `factorial`, `sum_list`, and `mystery` return a value. `mystery` adds the digits of `n`.

## 4. Verified expected outputs

`countdown(3)` prints:

```text
3
2
1
Done
```

`sum_to_n(3)` returns `6`.

`factorial(4)` returns `24`.

`sum_list([4, 7, 2])` returns `13`.

`mystery(246)` returns `12`.

Also verified:

- `countdown(0)` prints `Done`.
- `sum_to_n(0)` returns `0`.
- `factorial(0)` returns `1`.
- `sum_list([])` returns `0`.
- `mystery(0)` returns `0`.

## 5. Call-stack diagrams

Countdown:

```text
countdown(3) prints 3
  countdown(2) prints 2
    countdown(1) prints 1
      countdown(0) prints Done
      countdown(0) returns
    countdown(1) returns
  countdown(2) returns
countdown(3) returns
```

Summation:

```text
sum_to_n(3)
  sum_to_n(2)
    sum_to_n(1)
      sum_to_n(0) returns 0
    sum_to_n(1) returns 1
  sum_to_n(2) returns 3
sum_to_n(3) returns 6
```

List summation:

```text
sum_list([4, 7, 2], 0)
  sum_list([4, 7, 2], 1)
    sum_list([4, 7, 2], 2)
      sum_list([4, 7, 2], 3) returns 0
    sum_list([4, 7, 2], 2) returns 2
  sum_list([4, 7, 2], 1) returns 9
sum_list([4, 7, 2], 0) returns 13
```

Mystery:

```text
mystery(246)
  mystery(24)
    mystery(2)
      mystery(0) returns 0
    mystery(2) returns 2
  mystery(24) returns 6
mystery(246) returns 12
```

## 6. Trace tables

### countdown(3)

| Call | n | Action |
| --- | --- | --- |
| countdown(3) | 3 | print 3, call countdown(2) |
| countdown(2) | 2 | print 2, call countdown(1) |
| countdown(1) | 1 | print 1, call countdown(0) |
| countdown(0) | 0 | print Done, stop |

### sum_to_n(3)

| Call | n | Returned value |
| --- | --- | --- |
| sum_to_n(0) | 0 | 0 |
| sum_to_n(1) | 1 | 1 |
| sum_to_n(2) | 2 | 3 |
| sum_to_n(3) | 3 | 6 |

### factorial(4)

| Call | n | Returned value |
| --- | --- | --- |
| factorial(0) | 0 | 1 |
| factorial(1) | 1 | 1 |
| factorial(2) | 2 | 2 |
| factorial(3) | 3 | 6 |
| factorial(4) | 4 | 24 |

### sum_list([4, 7, 2])

| Call | index | values[index] | Returned value |
| --- | --- | --- | --- |
| sum_list(..., 3) | 3 | none | 0 |
| sum_list(..., 2) | 2 | 2 | 2 |
| sum_list(..., 1) | 1 | 7 | 9 |
| sum_list(..., 0) | 0 | 4 | 13 |

### mystery(246)

| Call | n | last digit | Returned value |
| --- | --- | --- | --- |
| mystery(0) | 0 | none | 0 |
| mystery(2) | 2 | 2 | 2 |
| mystery(24) | 24 | 4 | 6 |
| mystery(246) | 246 | 6 | 12 |

## 7. Time and auxiliary-space complexity

Each of these four functions does a constant amount of work in one call. Each recursive call uses a smaller number, or the next index.

| Function | Input size | Time | Auxiliary space |
| --- | --- | --- | --- |
| `countdown(n)` | n, when n is greater than 0 | O(n) | O(n) |
| `sum_to_n(n)` | n | O(n) | O(n) |
| `factorial(n)` | n | O(n) | O(n) |
| `sum_list(values, index=0)` | length of values | O(n) | O(n) |
| `mystery(n)` | number of digits in n | O(d) | O(d) |

The auxiliary space is the call stack. A loop that does the same first tasks can use O(1) extra space.

These Big-O statements describe the first lesson functions. They are not a full complexity course.

## 8. Common mistakes

- There is no base case, so the calls never stop.
- The recursive call uses the same `n` or the same `index`.
- `countdown` never prints `Done`.
- `sum_to_n` prints the sum and returns nothing.
- `factorial` returns 0 in the base case.
- `sum_list` forgets `index == len(values)`.
- `mystery` uses `n / 10` instead of `n // 10`, or forgets the base case `n == 0`.
- A loop is used where the task asks for recursion.

## 9. Ten presentation slides

Teach these slides in this order. Do not add a different example.

1. What is recursion?
2. Base case and recursive case.
3. Recursive countdown calls.
4. Recursive summation and returning values.
5. Factorial trace table.
6. Recursion with lists.
7. Common recursion mistakes.
8. Recursion versus loops and Big-O.
9. Original MAHAT 97103-style quiz.
10. Summary and GitHub homework.

The paste-ready slide text is in [gamma-handoff.md](gamma-handoff.md).

## 10. Exercises

| Order | Title | Path |
| --- | --- | --- |
| 1 | Recursive Countdown | [exercises/01-recursive-countdown](../exercises/01-recursive-countdown/README.md) |
| 2 | Sum to N | [exercises/02-recursive-sum-to-n](../exercises/02-recursive-sum-to-n/README.md) |
| 3 | Factorial | [exercises/03-factorial](../exercises/03-factorial/README.md) |
| 4 | Count List Elements | [exercises/04-count-list-items](../exercises/04-count-list-items/README.md) |
| 5 | Sum List Elements | [exercises/05-sum-list-elements](../exercises/05-sum-list-elements/README.md) |
| 6 | Count Target Occurrences | [exercises/06-count-target-occurrences](../exercises/06-count-target-occurrences/README.md) |

Exercise 5 uses `sum_list(values, index=0)`.

After those six writing exercises, the subject continues with reading, tracing, and exam-style practice. The full list is on [README.md](../README.md). The new exercises are original. They are not verified past-examination questions.

## 11. Original MAHAT-style quiz

This quiz is original practice. It is not a verified past-examination question. It has no public answer key.

A positive integer is a **rising pair number** when it has at least two digits and each digit is strictly smaller than the digit to its right.

```python
def digit_rise(num, prev):
    if num == 0:
        return True
    last = num % 10
    if last >= prev:
        return False
    return digit_rise(num // 10, last)


def is_rising_pair(num):
    if num < 10:
        return False
    return digit_rise(num // 10, num % 10)


def first_rising_pair(values, index=0):
    if index == len(values):
        return -1
    if is_rising_pair(values[index]):
        return values[index]
    return first_rising_pair(values, index + 1)
```

Questions:

1. Trace `is_rising_pair(1358)` and write the returned value.
2. Write the returned value of `is_rising_pair(1355)`.
3. What does `is_rising_pair(num)` do in general?
4. For `values = [21, 12, 123, 9]`, trace `first_rising_pair(values)` and write the returned value.
5. Write `all_rising_pair(values)`. Return `True` if every number is a rising pair number. An empty list returns `True`. Use recursion. Do not use a loop in `all_rising_pair`.

Teaching purpose: later 97103-style papers often ask students to trace a recursive helper, trace a list walk with an index, and write a recursive function. This quiz practices that shape after the six beginner exercises. It does not invent an official exam requirement.

The same quiz is on [exam-style-practice.md](../materials/exam-style-practice.md).

## 12. GitHub resources

- Subject page: [README.md](../README.md)
- Study guide: [study-guide.md](../materials/study-guide.md)
- Worked examples: [examples.py](../examples.py)
- Gamma handoff: [gamma-handoff.md](gamma-handoff.md)
- Presentation outline: [presentation-outline.md](presentation-outline.md)
- NotebookLM source: [notebooklm-source.md](notebooklm-source.md)
- Classroom text: [classroom.md](../materials/classroom.md)
- Exam-style practice: [exam-style-practice.md](../materials/exam-style-practice.md)
- Homework: [homework.md](../materials/homework.md)
- Assessment: [assessment.md](assessment.md)
