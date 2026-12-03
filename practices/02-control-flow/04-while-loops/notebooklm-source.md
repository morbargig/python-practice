# NotebookLM source — While Loops

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns this subject and can explain the input, the steps, and the printed output.

## Objectives

- Repeat while a condition stays true.
- Stop when the condition becomes false.
- Update the value that the condition tests.
- Recognize an infinite loop.
- Stop input at a sentinel value.

## Explanation

A `while` loop repeats while its condition is True. You update the tested value yourself.

```python
number = 1
while number <= 3:
    print(number)
    number = number + 1
```

If `number` never changes, and the condition stays True, the loop is infinite. It does not end.

A sentinel is a value that means stop. In these exercises, 0 often means stop. The sentinel is not one of the processed values.

`break` leaves the loop now. `continue` skips the rest of this pass and tests the condition again. Use them when they make the stop clearer. You can also stop by making the condition false.

`for` fits a known range. `while` fits a stop you discover while the program runs, such as a sentinel.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
