# NotebookLM source — Recursion

This is the spoken source for one subject. Use the same code, the same names, and the same teaching sequence as the lesson contract. Target length: 5 to 7 minutes.

Do not add a different algorithm. Do not change the examples.

## Purpose

The student can write a function that calls itself, write the base case and the recursive case, trace countdown, return a sum, trace factorial, walk a list with an index, and trace mystery of 246.

## Sequence

1. What is recursion?
2. Base case and recursive case.
3. Recursive countdown calls.
4. Recursive summation and returning values.
5. Factorial trace table.
6. Recursion with lists.
7. Common recursion mistakes.
8. Recursion versus loops and Big-O.
9. Original MAHAT 97103-style quiz, without answers.
10. Summary and GitHub homework.

## Spoken lesson

Recursion means a function calls itself. The new call must work on a smaller input.

The base case stops the calls. The recursive case calls the same function again. The base case is also called the stop condition.

Here is countdown.

```python
def countdown(n):
    if n <= 0:
        print("Done")
        return
    print(n)
    countdown(n - 1)
```

countdown of 3 prints 3, then 2, then 1, then Done. countdown of 3 calls countdown of 2. countdown of 2 calls countdown of 1. countdown of 1 calls countdown of 0. countdown of 0 prints Done and stops. Countdown prints. It does not return a result.

Here is summation.

```python
def sum_to_n(n):
    if n == 0:
        return 0
    return n + sum_to_n(n - 1)
```

sum_to_n of 3 returns 6. sum_to_n of 3 waits for sum_to_n of 2. That call waits for sum_to_n of 1. That call waits for sum_to_n of 0. sum_to_n of 0 returns 0. Then the waiting calls return 1, then 3, then 6. Those waiting calls are the call stack. Print and return stay different. The function returns.

Here is factorial.

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
```

factorial of 4 returns 24. The trace returns 1, then 1, then 2, then 6, then 24. The factorial of 0 is 1. If the base case returned 0, every later product would be 0.

Here is list summation.

```python
def sum_list(values, index=0):
    if index == len(values):
        return 0
    return values[index] + sum_list(values, index + 1)
```

sum_list of 4, 7, 2 returns 13. The first call uses index 0. Each later call uses the next index. When the index equals the length, the function returns 0. An empty list returns 0.

Here is mystery.

```python
def mystery(n):
    if n == 0:
        return 0
    return n % 10 + mystery(n // 10)
```

mystery of 246 returns 12. The last digit is 6, then 4, then 2. The base case is n equal to 0.

Common mistakes: no base case, a recursive call that uses the same input, a countdown that never prints Done, a sum that prints instead of returning, a factorial base case that returns 0, and a list walk that forgets the length check.

A loop can do these first tasks too. Recursion uses the call stack. For these first functions, the time is O of n, and the auxiliary space is O of n. A simple loop can use constant extra space. This is not a full complexity course.

After the six GitHub exercises, an original MAHAT 97103-style quiz asks students to trace mystery of 246, trace a helper, trace a list walk with an index, and write a recursive function. That quiz is unofficial. It is not a verified past examination. This podcast does not give the rising-pair quiz answers.

Homework after the first six exercises: Recursive Countdown, Sum to N, Factorial, Count List Elements, Sum List Elements, and Count Target Occurrences. Later GitHub exercises ask the student to predict, trace, and explain recursive code.

Hebrew: רקורסיה היא פונקציה שקוראת לעצמה. מקרה הבסיס עוצר את הקריאות.

## Worked example

countdown of 3 prints 3, 2, 1, Done.
sum_to_n of 3 returns 6.
factorial of 4 returns 24.
sum_list of 4, 7, 2 returns 13.
mystery of 246 returns 12.
