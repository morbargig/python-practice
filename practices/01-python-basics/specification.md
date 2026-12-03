# Python Basics specification

| | |
| --- | --- |
| Status | Implemented |
| Module | py.m01 Python Basics |
| Metadata | [curriculum.json](../../curriculum/metadata/curriculum.json) |

## Prerequisites

None. These subjects are the start of both learning paths.

## Required prior knowledge

- You can open a folder and run `python exercise.py`.
- You can read a short task and copy an example by hand.

## Learning objectives

1. Store a value in a variable.
2. Recognize an integer, a float, a string, and a bool.
3. Print a line with `print()`.
4. Read a line with `input()`.
5. Convert a numeric string with `int()`.
6. Add, subtract, multiply, and divide.
7. Use `//` and `%` to count whole groups and the leftover.
8. Name the input and the output before writing code.
9. Trace the algorithm by hand.
10. Check zero and other stated edge cases.
11. Explain the result in a few sentences.

## Nine steps

Every student page uses the same nine steps: read the problem, identify the input, identify the expected output, divide the problem into small steps, trace it by hand, write the code, test the result, check the edge cases, and explain the solution.

## Difficulty

Difficulty describes the task. It is not an official exam label.

| Level | Rule for this lesson |
| --- | --- |
| Beginner | One idea. No arithmetic, or a one-step trace. |
| Easy | One calculation. |
| Intermediate | Two or more calculations, or a formatted float. |
| Advanced | A sequence of `//` and `%` steps. |
| Challenge | Several steps and the largest-coin rule. |

Area and minutes-to-seconds are Easy. Each is one multiplication. The seconds split is Advanced. The average is Intermediate. The coin task is Challenge because of the order rule and the edge cases.

## Exam readiness

Exam readiness is a second label.

| Value | Student text | Meaning |
| --- | --- | --- |
| intro-practice | Practice | Early work in the lesson. |
| lesson-check | Lesson check | Useful at the end of the lesson. |

Do not use `official-exam` until the instructor supplies a syllabus. Lesson 01 has no official exam items.

## Activities

| Activity | Count | Why this count |
| --- | --- | --- |
| Write code | 10 | One new idea at a time, then the two longer algorithms. |
| Predict the output | 5 | Print, string versus integer, three divisions, a new time split, a new coin case. |
| Trace table | 3 | One addition, the time split, and the coin split. |
| Find and fix a bug | 3 | Missing `int()`, two strings multiplied, `/` used instead of `//`. |
| Complete the code | 3 | Subtract, one item cost, then groups and leftover before the time split. |
| Explain the algorithm | 2 | Why `83` is not `11`, and why the largest coin comes first. |
| Combined challenge | 2 | A greeting with an age, then cost plus coins. |

The counts match the lesson target. Each activity uses a different mistake or a different step. The folder order groups the types. The study order on the practice page is the teaching order.

## Not in this lesson

Loops, lists, conditions, and returning a value are later lessons. Coin counts use `//` and `%` only.

No Lesson 01 exercise implements a PDF source id. The PDF map stays in [source-map.json](../../curriculum/metadata/source-map.json).

## Tests

Public tests compare printed text. They include zero, negatives where the task allows them, and the boundaries named in each exercise. They do not prove that the program avoids a loop, and they do not measure speed. Explanation tests only check that the placeholder is gone.
