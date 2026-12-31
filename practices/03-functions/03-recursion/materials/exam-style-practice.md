# Exam-style practice — Recursion

This page is unofficial practice. It is not an official Mahat examination. It is not a verified past-examination paper.

No exam syllabus has been supplied. Do not treat these questions as official requirements.

## Four kinds of work

| Kind | Where | What it is |
| --- | --- | --- |
| Beginner recursion practice | The first three exercises | Countdown, sum to n, and factorial |
| Intermediate recursion practice | Exercises 4 to 6 | Recursive list count, list sum, and target count |
| Reading and tracing practice | Exercises 7 to 36 | Predict, trace, explain, debug, and one short write-from-trace task |
| Original MAHAT-style practice | This page | Extra unofficial tracing and writing questions |
| Verified past-examination questions | Not stored here | Official papers stay on the official exam site. This repository does not copy them. |

The official paper search is the Mahat examination archive, questionnaire 97103. This course does not invent official requirements from that archive.

## What published 97103 papers often ask

This is an observation from published papers, not a syllabus.

A recursion question on those papers often:

- gives one or two recursive functions
- asks you to trace a small input
- asks what the function does in general
- asks you to write a recursive function
- uses a helper function
- walks a list with an index
- uses a stopping condition
- uses integer division and remainder for digits

The first six exercises do not require digit recursion. `mystery(246)` is a locked tracing example. Later graded exercises do use digit walks, helpers, and list indexes. Those exercises are original. They are not verified past-examination questions.

## Optional intermediate practice

These tasks are not graded by pytest.

### Trace countdown

Trace `countdown(3)` from the subject page. Write each printed line, including `Done`. Name the base case.

### Trace a returned sum

Trace `sum_to_n(3)`. Write the returned value of each call, from the base case back to the first call.

### Index walk

The published list exercises already walk a list with an index. `sum_list(values, index=0)` is the locked list example.

### Trace mystery

Trace `mystery(246)` from the subject page. Write the returned value of each call, from the base case back to the first call. The locked result is 12.

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

## Original MAHAT-style questions

These questions are original practice. They are not copied from a past paper.

A positive integer is a **rising pair number** when it has at least two digits and each digit is strictly smaller than the digit to its right.

The functions below are given. Do not change them.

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

### Part a

1. Trace `is_rising_pair(1358)` and write the returned value.
2. Write the returned value of `is_rising_pair(1355)`.
3. What does `is_rising_pair(num)` do in general? Refer to the different cases of `num`.

### Part b

The list is `values = [21, 12, 123, 9]`.

1. Trace `first_rising_pair(values)` and write the returned value. You do not need to trace `is_rising_pair`.
2. What does `first_rising_pair` do in general?

### Part c

Write `all_rising_pair`. Keep this signature:

```python
def all_rising_pair(values):
```

Return `True` if every number in `values` is a rising pair number. Otherwise return `False`. An empty list returns `True`. Use recursion. Do not use a loop in `all_rising_pair`. You may write two functions that work together. You may call `is_rising_pair`.

This page has no answer key. The instructor reads the trace and the written function.

## After this page

Mock Exam 01 question 10, Mock Exam 02 question 10, and Mock Exam 03 question 10 are unofficial exam-style recursion questions already in this repository. They are not official papers.

- [Mock Exam 01 question 10](../../../../exams/mock-exam-01/questions/q10/README.md)
- [Mock Exam 02 question 10](../../../../exams/mock-exam-02/questions/q10/README.md)
- [Mock Exam 03 question 10](../../../../exams/mock-exam-03/questions/q10/README.md)

The three topic-specific recursion exams are listed on the [Recursion subject page](../README.md).
