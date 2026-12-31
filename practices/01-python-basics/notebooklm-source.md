# NotebookLM source — Lesson 01 Variables, input, and output

This document is the spoken source for the lesson. It uses the same order as the study guide and the notebook.

## Purpose

The student learns to read a small problem and turn it into input, steps, and printed output. The goal is the habit, not a long list of Python features.

The habit has nine steps. Read the problem. Identify the input. Identify the expected output. Divide the problem into small steps. Trace the algorithm by hand. Write the code. Test the result. Check the edge cases. Explain the solution.

An algorithm is the steps that turn the input into the output. An edge case is an allowed input at a limit. Zero is the first edge case in this lesson.

## Variables and types

A variable keeps a value under a name. In `age = 17`, the name is age and the value is 17. The next line, `print(age + 1)`, prints 18.

An integer is a whole number. Zero and negative numbers are integers when the task allows them.

A float is a number that can have a fraction. Division with `/` produces a float. `7 / 2` is `3.5`.

A string is text. Quotes mark a string. `input()` always gives a string, even when the person types digits.

A bool is `True` or `False`. `True` is not the text `"True"`. `print(4)` and `print("4")` can look the same. `4` is an integer. `"4"` is text. `4.0` is a float.

## print and input

`print` writes a value and ends the line. Lesson 01 programs print the result. They do not return it. Return is a later lesson.

`input()` reads one line. In the exercises, call it with empty parentheses. A message inside the parentheses is printed, and the test would then see extra text.

Two values on two lines need two calls to `input()`.

## The string and the integer

The string `"8"` joined to the string `"3"` is the string `"83"`. The integer 8 plus the integer 3 is 11. `int()` does the conversion. This is the main mistake in the early number exercises.

## Arithmetic

Addition, subtraction, and multiplication stay on integers when both values are integers.

`/` divides and can leave a fraction.

`*` and `/` run before `+` and `-`. `2 + 3 * 4` is 14. Parentheses run first, so `(2 + 3) * 4` is 20.

The last digit of a non-negative whole number is `number % 10`. For 83, `83 // 10` is 8 and `83 % 10` is 3.

`//` answers how many whole groups fit inside an amount. `%` answers what is left. Together they split one number into larger units.

One minute is 60 seconds. One hour is 3600 seconds. For 4000 seconds, the hours are `4000 // 3600`, which is 1. The leftover is `4000 % 3600`, which is 400. The minutes are `400 // 60`, which is 6. The leftover seconds are `400 % 60`, which is 40. The program prints `hours 1`, then `minutes 6`, then `seconds 40`. Minutes and seconds stay from 0 to 59 because the leftover is always smaller than the group size. The minutes must start from 400, not from 4000.

The same two operations make change. Change is payment minus price. For price 37 and payment 80, the change is 43. Coins of 10: 4, and 3 left. Coins of 5: 0, and 3 left. Coins of 1: 3. The largest coin comes first. If coins of 5 came first, the counts would not follow the rule. The lesson does not use a loop for this.

The original price and payment stay as they were. The change and the coin counts are new values.

## Average

The average of three numbers is their sum divided by 3. The result is a float. The exercises print two digits after the decimal point, so 5 is printed as 5.00. The form is `print(f"{average:.2f}")`.

There are always three lines in that exercise. The student does not read a count first, because a variable count needs a loop. Loops come later.

## What the student practices

The practice page has a study order. It starts with one printed line and a name. Then it adds integers, a prediction of 83 and 11, a bug where two strings are joined, age next year, and a short trace. Later it adds area, minutes, one item cost, a two-item bill, groups and leftover, the time split, the average, and coins. The last combined task finds a cost and then the coins for the change.

Prediction tasks ask the student to print the output of a shown program. Trace tasks ask for every name and every value. Debug tasks show a broken program in `buggy.py`. Completion tasks already read the input. Explanation tasks are quizzes. The student saves choices in `answers.json`. Pytest grades those choices.

Each coding exercise adds one idea or joins two ideas that were already practiced. None of them asks for a list, a condition, or a loop.

The PDF exercises `src.logic.01` through `src.logic.04` stay planned. Their original problem text is not stored in this repository, so they are not rewritten to fit this module.

## Visual tools

Python Tutor is the visual tool for this lesson. The student can step through a variable, a string join, and the three division signs. VisuAlgo is for later searching and sorting lessons. This lesson uses text diagrams for the 4000 second split and the coin split.

## Check

Before the student says an exercise is finished, the examples match and the edge cases in the exercise page have been checked. Zero, an exact group, and a leftover smaller than the next coin are the checks for this lesson.

A green GitHub check does not grade the exercises. The student runs pytest locally. A passing test checks the printed lines in that test file. It does not prove the speed of the program, and it does not prove that a forbidden tool was avoided.

No task in this lesson is an official exam. Lesson check means the task is useful at the end of the lesson.
