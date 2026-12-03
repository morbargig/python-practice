# NotebookLM source — For Loops

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns this subject and can explain the input, the steps, and the printed output.

## Objectives

- Repeat a step a known number of times.
- Walk a range of integers.
- Name the value that changes on each pass.
- Use start, stop, and step.
- Walk forward and backward.
- Put a condition inside a loop.

## Explanation

A `for` loop repeats when you know the values to visit. The loop variable is the value of the current pass.

```python
for number in range(1, 4):
    print(number)
for number in range(3, 0, -1):
    print(number)
```

`range(start, stop)` starts at start and stops before stop. `range(1, 4)` visits 1, 2, and 3. The step is the gap. `range(3, 0, -1)` visits 3, 2, and 1.

A condition inside the loop can skip a print. The loop still visits that value.

This subject does not ask you to keep a running total. A counter that adds values comes later.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
