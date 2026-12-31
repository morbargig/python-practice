# Recursion assessment

Answer in words or in a few lines of code. This page has no answer key. The instructor grades it.

A pytest pass does not answer this page.

## 1. Trace the output

What does this program print?

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)


countdown(3)
```

## 2. Trace a returned value

What does `sum_to_n(3)` return?

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

## 3. Find the bug

What is wrong?

```python
def factorial(n):
    if n == 0:
        return 0
    return n * factorial(n - 1)
```

## 4. Trace mystery

What does `mystery(246)` return?

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

## 5. Explain

In two or three sentences, explain the base case and the recursive case of `sum_list(values, index=0)`. Use the words base case, recursive case, and index.
