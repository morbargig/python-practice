# NotebookLM source — Basic Counters and Accumulators

This is the spoken source for one subject. It uses the same ideas as the subject page.

## Purpose

The student learns this subject and can explain the input, the steps, and the printed output.

## Objectives

- Count how many times a loop body runs.
- Add values into a running total.
- Start the counter or the total before the loop.
- Start a minimum or a maximum from the first value.
- Compute an average from a sum and a count.
- Process repeated input without storing it in a list.

## Explanation

A counter remembers how many times something happened. An accumulator remembers a running total or a running product.

```python
total = 0
total = total + 1
total = total + 2
total = total + 3
print(total)
```

`total` starts at 0. After 1, 2, and 3 it stores 6. If you forget the start, the first update has no value to add to.

A maximum is different. Do not start it at 0 when the values can be negative. 0 would look larger than every negative value. Start with the first real value.

```python
largest = -5
if -1 > largest:
    largest = -1
if -3 > largest:
    largest = -3
print(largest)
```

This prints `-1`. The later value `-3` does not replace it.

An average is the sum divided by how many values there are. Read the values one at a time. You do not need a list to keep them.

## Check

The student runs pytest for this subject. A green GitHub check does not grade the exercise. No task here is an official exam.
