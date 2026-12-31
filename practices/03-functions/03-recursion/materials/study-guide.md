# Recursion study guide

Read this page before the exercises. The locked examples are also on [lesson-contract.md](../instructor/lesson-contract.md).

## Learning objectives

- Write a function that calls itself.
- Write the base case and the recursive case.
- Trace recursive countdown calls.
- Return a value from recursive summation.
- Trace factorial in a table.
- Walk a list with recursion and an index.
- Trace `mystery(246)` and return the digit sum.
- Predict printed lines and returned values.
- Trace call order and return order.
- Explain what an unfamiliar recursive function does.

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

Recursion means a function calls itself. The call must move toward the base case. The base case is the stop condition.

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

`countdown(3)` prints `3`, then `2`, then `1`, then `Done`. The call `countdown(0)` prints `Done` and stops.

A recursive function can return a value. Print and return stay different.

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

Trace `sum_to_n(3)`:

- `sum_to_n(3)` waits for `sum_to_n(2)`
- `sum_to_n(2)` waits for `sum_to_n(1)`
- `sum_to_n(1)` waits for `sum_to_n(0)`
- `sum_to_n(0)` returns `0`
- then the waiting calls return `1`, `3`, and `6`

The waiting calls are the call stack.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

`factorial(4)` returns `24`. The factorial of 0 is 1. If the base case returned 0, every later product would be 0.

A list walk uses an index.

```python
def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)
```

`sum_list([4, 7, 2])` returns `13`. An empty list returns `0`.

A digit walk uses integer division and remainder.

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

`mystery(246)` returns `12`. `mystery(0)` returns `0`.

## Time and space

In these first exercises, each call does a small fixed amount of work, and the input shrinks by 1. The time is O(n). Each unfinished call stays on the call stack, so the auxiliary space is O(n). A simple loop can use O(1) extra space.

## Common mistakes

- There is no base case, so the calls never stop.
- The recursive call uses the same input, so the calls never get closer to the base case.
- The function prints when the task asks it to return.
- The base case of factorial returns 0.
- A list function forgets `index == len(values)`.
- `mystery` uses `/` instead of `//`, or never stops at 0.

## Reading and tracing

After you can write a short recursive function, read code that you did not write.

A print before the recursive call happens on the way down. A print after the recursive call happens on the way back.

```python
def show_down(n):
    if n == 0:
        print("stop")
        return
    print(n)
    show_down(n - 1)
```

`show_down(2)` prints `2`, then `1`, then `stop`.

```python
def show_up(n):
    if n == 0:
        print("stop")
        return
    show_up(n - 1)
    print(n)
```

`show_up(2)` prints `stop`, then `1`, then `2`.

Call order is the order the calls start. Return order is the order the calls finish. For a single chain of calls, the base case returns first.

`n == 0` and `n <= 0` are different stops. If `n` can be negative, `n == 0` does not stop at `-1`.

A helper can carry an extra parameter, such as an index or a running total. Trace that extra parameter on every call.

These study examples are not the graded exercises. The graded reading exercises are on the [subject page](../README.md).

## After the writing exercises

The first six exercises write recursive functions. The later exercises read, trace, and explain recursive code. Optional extra tracing is on [exam-style practice](exam-style-practice.md). That page is unofficial. This repository does not store a verified past examination paper.
