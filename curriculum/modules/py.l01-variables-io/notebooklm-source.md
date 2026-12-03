# NotebookLM source — Lesson 01 Variables, input, and output

This document is the spoken source for the lesson. It uses the same order as the study guide and the notebook.

## Purpose

The student learns to read a small problem and turn it into input, steps, and printed output. The goal is the habit, not a long list of Python features.

The habit has seven steps. Read the problem. Name the input. Name the output. Write the steps in words. Write the code. Test the examples. Check the edge cases.

An edge case is an allowed input at a limit. Zero is the first edge case in this lesson.

## Variables and types

A variable keeps a value under a name. In `age = 17`, the name is age and the value is 17.

An integer is a whole number. Zero and negative numbers are integers when the task allows them.

A float is a number that can have a fraction. Division with `/` produces a float. `7 / 2` is `3.5`.

A string is text. Quotes mark a string. `input()` always returns a string, even when the person types digits.

## print and input

`print` writes a value and ends the line. Lesson 01 programs print the result. They do not return it. Return is a later lesson.

`input()` reads one line. In the exercises, call it with empty parentheses. A message inside the parentheses is printed, and the test would then see extra text.

Two values on two lines need two calls to `input()`.

## The string and the integer

The string `"8"` joined to the string `"3"` is the string `"83"`. The integer 8 plus the integer 3 is 11. `int()` does the conversion. This is the main mistake in the early number exercises.

## Arithmetic

Addition, subtraction, and multiplication stay on integers when both values are integers.

`/` divides and can leave a fraction.

`//` answers how many whole groups fit inside an amount. `%` answers what is left. Together they split one number into larger units.

One minute is 60 seconds. One hour is 3600 seconds. For 4000 seconds, the hours are `4000 // 3600`, which is 1. The leftover is `4000 % 3600`, which is 400. The minutes are `400 // 60`, which is 6. The leftover seconds are `400 % 60`, which is 40. The printed line is `1 6 40`. Minutes and seconds stay from 0 to 59 because the leftover is always smaller than the group size.

The same two operations make change. Change is payment minus price. For price 37 and payment 80, the change is 43. Coins of 10: 4, and 3 left. Coins of 5: 0, and 3 left. Coins of 1: 3. The largest coin comes first. The lesson does not use a loop for this.

## Average

The average of three numbers is their sum divided by 3. The result is a float. The exercises print two digits after the decimal point, so 5 is printed as 5.00. The form is `print(f"{average:.2f}")`.

There are always three lines in that exercise. The student does not read a count first, because a variable count needs a loop. Loops come later.

## What the student practices

Ten exercises go from one printed line, to a name, to addition, age next year, rectangle area, minutes to seconds, seconds to hours, a two-item bill, an average, and coins. Each exercise adds one idea. None of them asks for a list, a condition, or a loop.

The PDF exercises about a purchase, change, and minutes stay in later lessons. Lesson 01 uses new numbers and new tasks so those source exercises are still unused.

## Check

Before the student says an exercise is finished, the examples match and the edge cases in the exercise page have been checked. Zero, an exact group, and a leftover smaller than the next coin are the checks for this lesson.
