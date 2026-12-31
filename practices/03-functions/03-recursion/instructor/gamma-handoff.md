# Gamma handoff — Recursion

Paste this file into Gamma. Build exactly 10 slides, in this order. Use only the code, outputs, and terms on this page. Do not invent a different example.

Source of truth: [lesson-contract.md](lesson-contract.md).

## Slide 1 — What is recursion?

Student-facing explanation:

A recursive function calls itself. The new call must work on a smaller input.

Exact Python code:

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

Expected output of `countdown(3)`:

```text
3
2
1
Done
```

Diagram description:

Show one box named `countdown(3)` with an arrow to a smaller box named `countdown(2)`.

Speaker notes:

Say that recursion means a function calls itself. Point to `countdown(n - 1)`. Expert is the track name. It is not a difficulty level.

Related GitHub resource:

- [Study guide](../materials/study-guide.md)
- [Recursive Countdown](../exercises/01-recursive-countdown/README.md)

## Slide 2 — Base case and recursive case

Student-facing explanation:

The base case stops the calls. The recursive case calls the same function with a smaller input. The base case is also called the stop condition.

Exact Python code:

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

Expected output of `countdown(3)`:

```text
3
2
1
Done
```

Diagram description:

Two labeled boxes: base case `n <= 0`, and recursive case print `n` then `countdown(n - 1)`.

Speaker notes:

If the input does not get smaller, the calls do not stop. `countdown(0)` prints `Done` and stops.

Related GitHub resource:

- [Lesson contract](lesson-contract.md)
- [Study guide](../materials/study-guide.md)

## Slide 3 — Recursive countdown calls

Student-facing explanation:

`countdown(3)` prints 3, then 2, then 1, then Done. Each call waits until the next call finishes.

Exact Python code:

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

Expected output:

```text
3
2
1
Done
```

Diagram description:

```text
countdown(3) prints 3
  countdown(2) prints 2
    countdown(1) prints 1
      countdown(0) prints Done
```

Speaker notes:

Trace the four calls. The last call is the base case. Countdown prints. It does not return a result.

Related GitHub resource:

- [Recursive Countdown](../exercises/01-recursive-countdown/README.md)

## Slide 4 — Recursive summation and returning values

Student-facing explanation:

`sum_to_n(3)` returns 6. Each call waits for the next call to return. Print and return stay different. The function returns. `main` can print that value.

Exact Python code:

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

Expected output:

`sum_to_n(3)` returns `6`.

Diagram description:

```text
sum_to_n(3)
  sum_to_n(2)
    sum_to_n(1)
      sum_to_n(0) returns 0
    sum_to_n(1) returns 1
  sum_to_n(2) returns 3
sum_to_n(3) returns 6
```

Speaker notes:

Read the returns from the base case back to the first call: 0, then 1, then 3, then 6. Do not print inside `sum_to_n`.

Related GitHub resource:

- [Sum to N](../exercises/02-recursive-sum-to-n/README.md)

## Slide 5 — Factorial trace table

Student-facing explanation:

`factorial(4)` returns 24. The factorial of 0 is 1.

Exact Python code:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

Expected output:

`factorial(4)` returns `24`.

Diagram description:

| Call | n | Returned value |
| --- | --- | --- |
| factorial(0) | 0 | 1 |
| factorial(1) | 1 | 1 |
| factorial(2) | 2 | 2 |
| factorial(3) | 3 | 6 |
| factorial(4) | 4 | 24 |

Speaker notes:

If the base case returned 0, every later product would be 0. Fill the table from the base case upward.

Related GitHub resource:

- [Factorial](../exercises/03-factorial/README.md)

## Slide 6 — Recursion with lists

Student-facing explanation:

`sum_list` walks a list with an index. The base case is `index == len(values)`. `sum_list([4, 7, 2])` returns 13.

Exact Python code:

```python
def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)
```

Expected output:

`sum_list([4, 7, 2])` returns `13`.

Diagram description:

```text
index 0: 4
index 1: 7
index 2: 2
index 3: stop, return 0
returns: 2, then 9, then 13
```

Speaker notes:

The first call uses `index=0`. Each recursive call uses `index + 1`. An empty list returns 0.

Related GitHub resource:

- [Sum List Elements](../exercises/05-sum-list-elements/README.md)
- [Count List Elements](../exercises/04-count-list-items/README.md)
- [Count Target Occurrences](../exercises/06-count-target-occurrences/README.md)

## Slide 7 — Common recursion mistakes

Student-facing explanation:

A recursive function fails when it never stops, when it does not move toward the base case, or when it prints instead of returning.

Exact Python code:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

Expected output:

`factorial(4)` returns `24`. A base case that returns 0 would make `factorial(4)` return 0.

Diagram description:

Five short mistake cards: no base case; same input again; missing `Done`; print instead of return; factorial base case returns 0.

Speaker notes:

Ask students to name the base case before they write the recursive case.

Related GitHub resource:

- [Study guide](../materials/study-guide.md)
- [Lesson contract](lesson-contract.md)

## Slide 8 — Recursion versus loops and Big-O

Student-facing explanation:

A loop can also count down, add to n, or add list values. Recursion uses the call stack. For these first functions, time is O(n) and auxiliary space is O(n). A simple loop can use O(1) extra space.

Exact Python code:

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

Expected output:

`sum_to_n(3)` returns `6`.

Diagram description:

Two columns. Left: recursive calls stacked. Right: a loop with one counter. Label recursive extra space O(n) and loop extra space O(1).

Speaker notes:

These Big-O statements describe the first lesson functions. They are not a full complexity course. Time and Space Complexity stays a later subject.

Related GitHub resource:

- [Lesson contract](lesson-contract.md)
- [Study guide](../materials/study-guide.md)

## Slide 9 — Original MAHAT 97103-style quiz

Student-facing explanation:

This quiz is original practice. It is not a verified past examination. First trace `mystery(246)`. Then trace the helper, then the list walk, then write a recursive function.

Exact Python code:

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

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

Expected output:

`mystery(246)` returns `12`.

Do not show the rising-pair quiz answers on the slide. Ask students to trace `is_rising_pair(1358)` and `first_rising_pair([21, 12, 123, 9])`.

Diagram description:

Three parts: trace a number, trace a list with an index, write `all_rising_pair(values)`.

Speaker notes:

The teaching purpose is the later exam shape: helper function, stopping condition, list index, and a written recursive function. This is unofficial practice. There is no public answer key.

Related GitHub resource:

- [Exam-style practice](../materials/exam-style-practice.md)
- [Lesson contract](lesson-contract.md)

## Slide 10 — Summary and GitHub homework

Student-facing explanation:

A recursive function needs a base case and a recursive case. Countdown prints. Summation, factorial, and list summation return a value.

Exact Python code:

```python
countdown(3)
print(sum_to_n(3))
print(factorial(4))
print(sum_list([4, 7, 2]))
print(mystery(246))
```

Expected output:

```text
3
2
1
Done
6
24
13
12
```

Diagram description:

A checklist of the six GitHub exercises, in order.

Speaker notes:

Homework starts with the six writing exercises. After that, the subject page lists the reading and tracing exercises. Run pytest on one exercise folder at a time.

Related GitHub resource:

- [Subject page](../README.md)
- [Homework](../materials/homework.md)
- Recursive Countdown: `practices/03-functions/03-recursion/exercises/01-recursive-countdown`
- Sum to N: `practices/03-functions/03-recursion/exercises/02-recursive-sum-to-n`
- Factorial: `practices/03-functions/03-recursion/exercises/03-factorial`
- Count List Elements: `practices/03-functions/03-recursion/exercises/04-count-list-items`
- Sum List Elements: `practices/03-functions/03-recursion/exercises/05-sum-list-elements`
- Count Target Occurrences: `practices/03-functions/03-recursion/exercises/06-count-target-occurrences`
