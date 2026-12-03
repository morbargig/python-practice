# NotebookLM source — Input and Output

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns input and output and can explain the input, the steps, and the printed output.

## Objectives

- Print one line with print().
- Print more than one value on one line.
- Read one line with input().
- Read more than one line.
- Call input() with empty parentheses.

## Explanation

`print` writes a value, then ends the line.

```python
print("Hello, Python")
```

The screen shows `Hello, Python`.

`input()` reads one line and gives you a string.

```python
name = input()
print("Hello, " + name)
```

If the line is `Ada`, the program prints `Hello, Ada`.

Call `input()` with no text inside the parentheses. Text inside `input()` is also printed. The tests expect only the result.

Each value is on its own line. These programs print the result. They do not return it.

`print("red", "blue")` writes `red blue` on one line. The comma puts one space between the values.

Two values need two calls to `input()`. Each call reads one line. A city such as `Tel Aviv` is one line when it contains a space.

A message inside `input("Name: ")` is printed too. These exercises call `input()` with empty parentheses.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
