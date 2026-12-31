# Recursion

Subject id: `py.m14.recursion`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

This subject lives in Functions. The subject id stays `py.m14.recursion`. Recursion still needs Lists. This subject is on the expert algorithms track. Expert is the track name. It is not a difficulty level. The first six exercises stay beginner and intermediate practice. The later exercises read, trace, and explain recursive code. They are not an official exam.

The source of truth for the examples is [lesson-contract.md](instructor/lesson-contract.md).

## What you will learn

- Write a function that calls itself.
- Write the base case and the recursive case.
- Trace recursive countdown calls.
- Return a value from recursive summation.
- Trace factorial in a table.
- Walk a list with recursion and an index.
- Trace `mystery(246)` and return the digit sum.
- Predict printed lines and returned values from unfamiliar recursive code.
- Trace call order and return order.
- Explain what a recursive function does.
- Find a bug in a recursive function and write a corrected function.

## Why it is useful

Some problems are smaller copies of the same problem. A countdown of 3 prints 3, then a countdown of 2. A list sum adds the current element, then sums from the next index.

Later exam-style questions often give a recursive function, ask you to trace it, and then ask you to write a recursive function. This subject teaches the first steps for that work.

## Prerequisites

- Parameters and Return (`py.m03.parameters`)
- For Loops (`py.m02.for-loops`)
- While Loops (`py.m02.while-loops`)
- Lists (`py.m04.lists`)

The first three exercises use numbers. The last three exercises use lists. Lists is published. Recursion does not depend on Counting Algorithms.

## Learning paths

- Algorithmic exam preparation: not required.
- Professional Python development: not required.
- Expert algorithms track: required.

## Python features introduced

- Recursion: a function calls itself.
- Base case: the call that stops.
- Recursive case: the call that uses a smaller input.
- Call stack: the unfinished calls wait until the later call returns.

## Explanation

A recursive function calls itself. The call must move toward the base case.

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

`countdown(3)` prints:

```text
3
2
1
Done
```

The base case is `n <= 0`. That call prints `Done` and stops. The recursive case prints `n` and calls `countdown(n - 1)`.

A function can return a value:

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

`sum_to_n(3)` returns `6`. Each call waits for the next call to return. That waiting is the call stack.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

`factorial(4)` returns `24`. The factorial of 0 is 1.

A list walk uses an index. The base case is `index == len(values)`.

```python
def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)
```

`sum_list([4, 7, 2])` returns `13`. The first call uses `index=0`.

A later tracing example adds the digits of a number:

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

`mystery(246)` returns `12`. The last digit is 6, then 4, then 2. The base case is `n == 0`.

Print and return stay different. Countdown prints. The other functions in this subject return a value, and `main` prints that value.

Each call in these first exercises does a constant amount of work, and the input gets smaller by 1. The time is O(n). The call stack also grows with that size, so the auxiliary space is O(n). A simple loop can use O(1) extra space.

This subject does not teach trees, backtracking, or dynamic programming. Those stay later subjects.

## Working examples

Run [examples.py](examples.py) from this folder.

## Exercises

Work through the parts in order. Each part stays in its own folders.

### Part 1 — Learn Recursion

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m14.rec.e01` | write-code | Beginner | [Recursive Countdown](exercises/01-recursive-countdown/README.md) |
| `py.m14.rec.e02` | write-code | Beginner | [Sum to N](exercises/02-recursive-sum-to-n/README.md) |
| `py.m14.rec.e03` | write-code | Easy | [Factorial](exercises/03-factorial/README.md) |
| `py.m14.rec.e04` | write-code | Easy | [Count List Elements](exercises/04-count-list-items/README.md) |
| `py.m14.rec.e05` | write-code | Intermediate | [Sum List Elements](exercises/05-sum-list-elements/README.md) |
| `py.m14.rec.e06` | write-code | Intermediate | [Count Target Occurrences](exercises/06-count-target-occurrences/README.md) |

### Part 2 — Read and Trace Recursive Code

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m14.rec.p01` | predict-output | Beginner | [Predict Print Before the Call](exercises/07-predict-print-before-the-call/README.md) |
| `py.m14.rec.p02` | predict-output | Beginner | [Predict Print After the Call](exercises/08-predict-print-after-the-call/README.md) |
| `py.m14.rec.p03` | predict-output | Easy | [Predict Print Before and After](exercises/09-predict-print-before-and-after/README.md) |
| `py.m14.rec.p04` | predict-output | Easy | [Predict a Different Stopping Sum](exercises/10-predict-a-different-stopping-sum/README.md) |
| `py.m14.rec.p05` | predict-output | Intermediate | [Predict Digit Printing](exercises/11-predict-digit-printing/README.md) |
| `py.m14.rec.p06` | predict-output | Intermediate | [Predict Conditional Recursion](exercises/12-predict-conditional-recursion/README.md) |
| `py.m14.rec.p07` | predict-output | Intermediate | [Predict a List Walk Print](exercises/13-predict-a-list-walk-print/README.md) |
| `py.m14.rec.p08` | predict-output | Advanced | [Predict Two Function Calls](exercises/14-predict-two-function-calls/README.md) |
| `py.m14.rec.t01` | trace-table | Easy | [Trace Recursive Calls](exercises/15-trace-recursive-calls/README.md) |
| `py.m14.rec.t02` | trace-table | Easy | [Trace Returned Values](exercises/16-trace-returned-values/README.md) |
| `py.m14.rec.t03` | trace-table | Intermediate | [Trace an Index Walk](exercises/17-trace-an-index-walk/README.md) |
| `py.m14.rec.t04` | trace-table | Advanced | [Trace Two Cooperating Functions](exercises/18-trace-two-cooperating-functions/README.md) |

### Part 3 — Understand Recursive Algorithms

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m14.rec.w01` | explain | Easy | [Explain a Number Function](exercises/19-explain-a-number-function/README.md) |
| `py.m14.rec.w02` | explain | Intermediate | [Explain a Digit Function](exercises/20-explain-a-digit-function/README.md) |
| `py.m14.rec.w03` | explain | Intermediate | [Explain a List Function](exercises/21-explain-a-list-function/README.md) |
| `py.m14.rec.w04` | explain | Advanced | [Explain a Boolean List Function](exercises/22-explain-a-boolean-list-function/README.md) |
| `py.m14.rec.w05` | explain | Advanced | [Explain a List Walk Function](exercises/23-explain-a-list-walk-function/README.md) |
| `py.m14.rec.w06` | explain | Challenge | [Explain a Helper Function](exercises/24-explain-a-helper-function/README.md) |

### Part 4 — Exam-Style Recursion Practice

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m14.rec.p09` | predict-output | Beginner | [Identify the Base Case](exercises/25-identify-the-base-case/README.md) |
| `py.m14.rec.p10` | predict-output | Beginner | [Identify the Changing Argument](exercises/26-identify-the-changing-argument/README.md) |
| `py.m14.rec.p11` | predict-output | Easy | [Determine When Recursion Stops](exercises/27-determine-when-recursion-stops/README.md) |
| `py.m14.rec.p12` | predict-output | Advanced | [Compare Two Recursive Functions](exercises/28-compare-two-recursive-functions/README.md) |
| `py.m14.rec.d01` | debug | Easy | [Debug a Countdown](exercises/29-debug-a-countdown/README.md) |
| `py.m14.rec.d02` | debug | Intermediate | [Debug a Returned Sum](exercises/30-debug-a-returned-sum/README.md) |
| `py.m14.rec.d03` | debug | Intermediate | [Debug a List Total](exercises/31-debug-a-list-total/README.md) |
| `py.m14.rec.d04` | debug | Advanced | [Debug a Zero Count](exercises/32-debug-a-zero-count/README.md) |
| `py.m14.rec.c01` | complete-code | Beginner | [Complete the Base Case](exercises/33-complete-the-base-case/README.md) |
| `py.m14.rec.c02` | complete-code | Intermediate | [Complete the Recursive Step](exercises/34-complete-the-recursive-step/README.md) |
| `py.m14.rec.c03` | complete-code | Intermediate | [Fix the Helper Count](exercises/35-fix-the-helper-count/README.md) |
| `py.m14.rec.e07` | write-code | Challenge | [Write from a Trace](exercises/36-write-from-a-trace/README.md) |

These exercises are unofficial practice. They are not verified past-examination questions. Extra optional tracing is on [exam-style practice](materials/exam-style-practice.md). That page is unofficial.

Public tests store the expected printed lines or returned values. A person who reads a test file can see those values. They are not hidden. An explain exercise also has a short written answer. Pytest checks the structured lines. The instructor reads the words.

## Topic exams

These papers are unofficial recursion practice. They are not a complete 97103 paper. They are not an official Mahat examination.

| Exam | Time | What it practices |
| --- | --- | --- |
| [Recursion Exam 01 — Foundation](../../../exams/recursion-exam-01/README.md) | 50 minutes | Base cases, calls and returns, digit recursion, list walks, short traces |
| [Recursion Exam 02 — Intermediate](../../../exams/recursion-exam-02/README.md) | 75 minutes | Helper functions, digit conditions, list search, early stops, explanations |
| [Recursion Exam 03 — MAHAT-level](../../../exams/recursion-exam-03/README.md) | 110 minutes | Multi-part traces, cooperating functions, two indexes, writing a recursive function |

A full unofficial 10-question paper is [Mock Exam 03](../../../exams/mock-exam-03/README.md). Research notes are in [research/mahat-97103](../../../research/mahat-97103/README.md).

## What you will build

You will print a countdown, return a sum, return a factorial, count list elements, add list elements, and count a target. Then you will predict, trace, and explain recursive code. A few later tasks complete or write a short recursive function.

## How you test

From the repository root:

```bash
python -m pytest practices/03-functions/03-recursion
```

A print check shows the input, the expected lines, and the printed lines. A return check shows the expected value and the returned value. An unfinished starter is UNRESOLVED. A wrong result is FAIL.

A passing test checks the values named on the exercise page. It does not prove speed, and it does not prove that every restriction was followed.

## How you know you understood

- You can name the base case and the recursive case in `countdown`.
- You can trace `sum_to_n(3)` and write the returned value.
- You can say why `factorial(0)` is 1.
- You can walk `[4, 7, 2]` with `sum_list` and stop when the index equals the length.
- You can trace `mystery(246)` and write the returned value 12.
- You can predict printed lines when a function prints before a call, after a call, or both.
- You can write a call table in call order and a return table in return order.
- You can name the purpose of an unfamiliar recursive function.
- You can say when `n == 0` and `n <= 0` stop on different inputs.

## Materials

| Material | File |
| --- | --- |
| Lesson contract | [lesson-contract.md](instructor/lesson-contract.md) |
| Study guide | [study-guide.md](materials/study-guide.md) |
| Worked examples | [examples.py](examples.py) |
| Gamma handoff | [gamma-handoff.md](instructor/gamma-handoff.md) |
| Gamma source | [presentation-outline.md](instructor/presentation-outline.md) |
| NotebookLM source | [notebooklm-source.md](instructor/notebooklm-source.md) |
| Classroom text | [classroom.md](materials/classroom.md) |
| Exam-style practice | [exam-style-practice.md](materials/exam-style-practice.md) |
| Topic exams | [Recursion Exam 01](../../../exams/recursion-exam-01/README.md), [02](../../../exams/recursion-exam-02/README.md), [03](../../../exams/recursion-exam-03/README.md) |
| Homework | [homework.md](materials/homework.md) |
| Assessment | [assessment.md](instructor/assessment.md) |
| Instructor specification | [specification.md](instructor/specification.md) |
| Synchronization report | [synchronization-report.md](instructor/synchronization-report.md) |

## How to work

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Some programs print. Some functions return a value. Print and return stay different. Do not use a dictionary, a set, or a tuple.

## עברית

רקורסיה היא פונקציה שקוראת לעצמה. מקרה הבסיס עוצר את הקריאות. המקרה הרקורסיבי קורא שוב עם קלט קטן יותר. הדפסה והחזרה הן פעולות שונות.
