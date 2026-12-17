# Gamma source — Lesson 01

Paste this outline into Gamma. One heading is one slide. Speaker notes are the bullets.

## Slide 1 — Lesson 01: Variables, input, and output

- We read a problem, name the input, and name the output.
- Then we write a short Python program that prints the result.

## Slide 2 — What you will be able to do

- Store a value in a variable.
- Use an integer, a float, a string, and a bool.
- Read with `input()` and print with `print()`.
- Turn a string into an integer or a float.
- Add, subtract, multiply, and divide.
- See that `*` and `/` run before `+` and `-`.
- Split one amount into whole groups and a leftover.

## Slide 3 — Nine steps

- Read the problem.
- Identify the input.
- Identify the expected output.
- Divide the problem into small steps. Design the algorithm.
- Trace the algorithm by hand.
- Write the code.
- Test the result.
- Check the edge cases.
- Explain the solution.

## Slide 4 — A variable

- `age = 17`
- The name is `age`. The value is `17`.
- `print(age + 1)` prints `18`.
- Python Tutor can show this one line at a time.

## Slide 5 — Four types

- Integer: `17`, `0`, `-2`.
- Float: `3.5`. A float can have a fraction.
- String: `"Ada"`. The quotes mark text.
- Bool: `True` or `False`. It is not the text `"True"`.
- `4` and `"4"` can look the same. The types are different.

## Slide 6 — print

- `print("Hello, Python")` writes one line.
- In this lesson the answer is printed.
- We do not return the answer yet.

## Slide 7 — input gives a string

- `name = input()` reads one line.
- The result is a string.
- `print("Hello, " + name)` joins two strings.
- Call `input()` with empty parentheses in the exercises.

## Slide 8 — int()

- `"8" + "3"` is the string `83`.
- `int("8") + int("3")` is the integer `11`.
- Convert before you do arithmetic.

## Slide 9 — Arithmetic

- `+` add, `-` subtract, `*` multiply.
- `/` divides and can give a float. `7 / 2` is `3.5`.
- `2 + 3 * 4` is `14`. `(2 + 3) * 4` is `20`.
- `//` is how many whole groups. `7 // 2` is `3`.
- `%` is what is left. `7 % 2` is `1`.
- `83 // 10` is `8`. `83 % 10` is `3`.

## Slide 10 — 4000 seconds

- Hours: `4000 // 3600` is `1`.
- Left: `4000 % 3600` is `400`.
- Minutes: `400 // 60` is `6`.
- Seconds: `400 % 60` is `40`.
- Print `hours 1`, then `minutes 6`, then `seconds 40`.
- Start the minutes from the leftover.

## Slide 11 — Change in coins

- Price 37. Payment 80. Change `43`.
- Coins of 10: `4`. Left: `3`.
- Coins of 5: `0`. Coins of 1: `3`.
- Take the largest coin first. No loop.

## Slide 12 — Average

- Average of 4, 5, and 6: `(4 + 5 + 6) / 3`.
- Print with two digits after the decimal point: `5.00`.
- The print form is `print(f"{average:.2f}")`.

## Slide 13 — Seven kinds of practice

- Write code.
- Predict the output.
- Complete a trace table.
- Find and fix a bug.
- Complete missing code.
- Explain an algorithm.
- Solve a combined challenge.
- Follow the study order. Do not skip the trace before the long tasks.

## Slide 14 — Edge cases

- Check 0 when 0 is allowed.
- A negative number is allowed only when the task says so.
- An exact hour leaves 0 minutes and 0 seconds.
- Equal price and payment leaves 0 coins.

## Slide 15 — Your work

- Write inside `main`.
- Run `pytest` on one exercise folder, then on the whole lesson.
- A failure shows the input, the expected lines, and your lines.
- The GitHub check does not grade the answer. Your computer does.
- Lesson check is not an official exam.
