# Python Basics study guide

The subject pages are the teaching units. This page keeps the combined text from Lesson 01.

| Subject | Page |
| --- | --- |
| Variables | [variables](01-variables/README.md) |
| Data types | [data types](02-data-types/README.md) |
| Input and output | [input and output](03-input-and-output/README.md) |
| Type conversion | [type conversion](04-type-conversion/README.md) |
| Arithmetic operators | [arithmetic](05-arithmetic/README.md) |
| Integer division and remainder | [integer division](06-integer-division/README.md) |

Read this page before the exercises. The exercises use only the ideas on this page.

## Learning objectives

You will learn to:

- Keep a value in a variable.
- Tell an integer, a float, a string, and a bool apart.
- Tell a value from its text.
- Print a result with `print()`.
- Read a line with `input()`.
- Turn a string into an integer with `int()`.
- Turn a decimal string into a float with `float()`.
- Turn a number into text with `str()`.
- Add, subtract, multiply, and divide.
- See that `*` and `/` run before `+` and `-`.
- Split one amount into groups with `//` and `%`.
- Take the last digit with `% 10`.
- Name the input and the output before you write code.
- Trace an algorithm by hand.

## Nine steps for every problem

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. An algorithm is those steps.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution in your own words.

An edge case is a limit the problem still allows. Zero is a common edge case. A negative number is an edge case only when the problem allows it.

## Words that stay different

Use the [glossary](../../curriculum/glossary.md).

- `print` writes a line. `return` gives a value back from a function. This lesson prints. It does not return.
- A value is the number or the text. An index is a position number. This lesson does not use an index.
- Input is what the program reads. Output is what the program prints.
- Greater than does not include equal. Greater than or equal to does include equal.
- The original data is what you start with. New data is what you build.

## A variable

A variable has a name and a value.

```python
age = 17
```

`age` is the name. `17` is the value. You can use the name later.

```python
print(age + 1)
```

The screen shows `18`.

Watch the same steps in [Python Tutor](https://pythontutor.com/render.html#code=age%20%3D%2017%0Aprint%28age%20%2B%201%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

Python Tutor shows one line at a time. It is useful for variables, conditions, loops, functions, lists, nested loops, and recursion. This lesson uses it for variables and arithmetic only.

[VisuAlgo](https://visualgo.net/en) shows searching, sorting, and data structures. This lesson does not use it. Later lessons will.

## Three types

An integer is a whole number. `17`, `0`, and `-2` are integers.

A float is a number that can have a fraction. `3.5` and `20.0` are floats.

A string is text. `"Ada"` and `"Hello, Python"` are strings. The quotes mark the text. They are not part of the value.

Each of these values is an object. `type(4).__name__` prints `int`. Inside `main`, `locals()` lists the names and the objects they hold. You may call it to look. The check reads that list. You still print the result the task asks for.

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
print("8" + "3")
print(int("8") + int("3"))
```

The first line prints `83`. The second line prints `11`.

Watch both lines in [Python Tutor](https://pythontutor.com/render.html#code=print%28%228%22%20%2B%20%223%22%29%0Aprint%28int%28%228%22%29%20%2B%20int%28%223%22%29%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

`int()` turns a string into an integer. Use it when the problem asks for a number.

## Arithmetic

| Sign | Meaning | Example | Result |
| --- | --- | --- | --- |
| `+` | add | `8 + 3` | `11` |
| `-` | subtract | `10 - 3` | `7` |
| `*` | multiply | `4 * 6` | `24` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | how many whole groups | `7 // 2` | `3` |
| `%` | what is left | `7 % 2` | `1` |

`/` gives a float. `//` and `%` give integers when both numbers are integers.

`/` is not the same as `//`. Greater than is not the same as greater than or equal to. This lesson uses greater than or equal to only for the coin rule: the payment is greater than or equal to the price.

Watch the three division lines in [Python Tutor](https://pythontutor.com/render.html#code=print%287%20%2F%202%29%0Aprint%287%20%2F%2F%202%29%0Aprint%287%20%25%202%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

### Hours, minutes, and seconds

One minute is 60 seconds. One hour is 3600 seconds.

Worked example: 4000 seconds.

```text
4000 seconds

hours   = 4000 // 3600 = 1
left    = 4000 %  3600 = 400
minutes =  400 //   60 = 6
seconds =  400 %    60 = 40

Output:
hours 1
minutes 6
seconds 40
```

Start the minutes from the leftover, not from 4000. Minutes and seconds stay from 0 to 59 because the leftover is smaller than the group size.

### Coins of 10, 5, and 1

Worked example: the price is 37 and the payment is 80.

```text
price = 37
payment = 80
change = 80 - 37 = 43

coins of 10:  43 // 10 = 4     left = 43 % 10 = 3
coins of 5:    3 //  5 = 0     left =  3 %  5 = 3
coins of 1: 3

Output:
tens 4
fives 0
ones 3
```

Use the largest coin first. Then the next coin. This uses no loop.

The original numbers stay 37 and 80. The change and the coin counts are new values.

## An average

The average of three numbers is their sum divided by 3.

```python
average = (4 + 5 + 6) / 3
print(f"{average:.2f}")
```

The output is `5.00`. Two digits after the decimal point means `5.00`, not `5`.

`7 / 2` prints `3.5`. That line does not ask for two digits. Use the `.2f` form only when the task asks for two digits.

## Where you write the program

Each coding exercise has `exercise.py`. Write inside `main`. The last two lines run `main` when you start the file.

```bash
python exercise.py
```

## Activity types

The lesson uses seven kinds of work. Do them in the order on the [practice page](README.md).

| Activity | What you do |
| --- | --- |
| Write code | Write the whole program inside `main`. |
| Predict the output | Read a short program. Print what it would print. |
| Trace table | Trace the steps by hand. Print the result named on the exercise page. |
| Find and fix a bug | Read `buggy.py`. Write the fixed program. |
| Complete the code | The input is already read. Write the missing lines. |
| Explain the algorithm | Choose the quiz answers in `answers.json`. |
| Combined challenge | Use two earlier ideas in one program. |

## What this lesson does not use

Loops, lists, conditions, and returning a value are later lessons. Coin counts use `//` and `%` only.

A row, a column, and an adjacent cell are defined in the glossary for later lessons. This lesson does not use them.

## Practice

The exercises are in [the lesson 01 practice list](README.md).

The same worked examples, with output, are in [examples.py](examples.py). Those numbers are not the exercise tests.

## A bool

A bool is `True` or `False`.

```python
print(True)
print("True")
```

Both lines look the same. The first value is a bool. The second value is text.

## A value and its text

```python
print(4)
print("4")
print(4.0)
```

`4` is an integer. `"4"` is text. `4.0` is a float. The float keeps the decimal point.

## Order of operations

`*` and `/` run before `+` and `-`.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
```

The first line prints `14`. The second line prints `20`. Parentheses run first.

## The last digit

```python
print(83 // 10)
print(83 % 10)
```

The lines are `8` and `3`. `% 10` keeps the last digit. This uses no loop.
