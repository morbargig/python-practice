# Lesson 01 study guide — Variables, input, and output

Read this page before the exercises. The exercises use only the ideas on this page.

## Learning objectives

You will learn to:

- Keep a value in a variable.
- Tell an integer, a float, and a string apart.
- Print a result with `print()`.
- Read a line with `input()`.
- Turn a string into an integer with `int()`.
- Add, subtract, multiply, and divide.
- Split one amount into groups with `//` and `%`.
- Name the input and the output before you write code.

## Seven steps for every problem

1. Read the problem.
2. Name the input.
3. Name the output.
4. Write the steps in words.
5. Write the code.
6. Test the examples.
7. Check the edge cases.

An edge case is a limit the problem still allows. Zero is a common edge case. A negative number is an edge case only when the problem allows it.

## A variable

A variable has a name and a value.

```python
age = 17
```

`age` is the name. `17` is the value. You can use the name later.

```python
print(age + 1)
```

## Three types

An integer is a whole number. `17`, `0`, and `-2` are integers.

A float is a number that can have a fraction. `3.5` and `20.0` are floats.

A string is text. `"Ada"` and `"Hello, Python"` are strings. The quotes mark the text. They are not part of the value.

## print

`print` writes a value, then ends the line.

```python
print("Hello, Python")
```

The screen shows:

```text
Hello, Python
```

In this lesson the result is printed. `main` does not return the result. Return comes in a later lesson.

## input

`input()` reads one line and gives you a string.

```python
name = input()
print("Hello, " + name)
```

If the line is `Ada`, the program prints `Hello, Ada`.

Call `input()` with no text inside the parentheses. Text inside `input()` is also printed. The tests expect only the result.

Each value in these exercises is on its own line. Two numbers need two calls to `input()`.

## Type conversion

`input()` always gives a string. The string `"8"` is not the integer `8`.

```python
"8" + "3"    # the string 83
int("8") + int("3")    # the integer 11
```

`int()` turns a string into an integer. Use it when the problem asks for a number.

## Arithmetic

| Sign | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | add | `8 + 3` | `11` |
| `-` | subtract | `50 - 24` | `26` |
| `*` | multiply | `4 * 6` | `24` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | how many whole groups | `7 // 2` | `3` |
| `%` | what is left | `7 % 2` | `1` |

`/` gives a float. `//` and `%` give integers when both numbers are integers.

### Hours, minutes, and seconds

One minute is 60 seconds. One hour is 3600 seconds.

Worked example: 4000 seconds.

1. How many whole hours? `4000 // 3600` is `1`.
2. What is left? `4000 % 3600` is `400`.
3. How many whole minutes in 400? `400 // 60` is `6`.
4. What is left? `400 % 60` is `40`.

The output is `1 6 40`.

### Coins of 10, 5, and 1

Worked example: the price is 37 and the payment is 80.

1. Change is `80 - 37`, so change is `43`.
2. Coins of 10: `43 // 10` is `4`. Left: `43 % 10` is `3`.
3. Coins of 5: `3 // 5` is `0`. Left: `3 % 5` is `3`.
4. Coins of 1: `3`.

Use the largest coin first. Then the next coin. This uses no loop.

## An average

The average of three numbers is their sum divided by 3.

```python
average = (4 + 5 + 6) / 3
print(f"{average:.2f}")
```

The output is `5.00`. Two digits after the decimal point means `5.00`, not `5`.

## Where you write the program

Each exercise has `exercise.py`. Write inside `main`. The last two lines run `main` when you start the file.

```bash
python exercise.py
```

## Practice

The ten exercises are in [the lesson 01 practice list](../../../practices/lesson-01/README.md). Finish them in order.

The same examples, with output, are in [examples.py](examples.py).
