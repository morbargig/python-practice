# Basic Counters and Accumulators

Basic Counters and Accumulators · implemented

Subject id: `py.m02.basic-counters`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Count how many times a loop body runs.
- Add values into a running total.
- Start the counter or the total before the loop.
- Start a minimum or a maximum from the first value.
- Compute an average from a sum and a count.
- Process repeated input without storing it in a list.

## Prerequisites

For Loops and While Loops, subjects `py.m02.for-loops` and `py.m02.while-loops`.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.cnt.p01` | predict-output | Easy | [Predict a Running Total](exercises/01-predict-a-running-total/README.md) |
| `py.m02.cnt.e01` | write-code | Easy | [Print with a Counter](exercises/02-print-with-a-counter/README.md) |
| `py.m02.cnt.t01` | trace-table | Easy | [Trace a Sum](exercises/03-trace-a-sum/README.md) |
| `py.m02.cnt.c01` | complete-code | Easy | [Complete the Start Value](exercises/04-complete-the-start-value/README.md) |
| `py.m02.cnt.e02` | write-code | Easy | [Sum from 1 to N](exercises/05-sum-from-1-to-n/README.md) |
| `py.m02.cnt.e03` | write-code | Easy | [Count Even Numbers](exercises/06-count-even-numbers/README.md) |
| `py.m02.cnt.e04` | write-code | Intermediate | [Count Divisible Values](exercises/07-count-divisible-values/README.md) |
| `py.m02.cnt.e05` | write-code | Intermediate | [Sum of Even Numbers](exercises/08-sum-of-even-numbers/README.md) |
| `py.m02.cnt.e06` | write-code | Intermediate | [Factorial](exercises/09-factorial/README.md) |
| `py.m02.cnt.e07` | write-code | Intermediate | [Count Positive Inputs](exercises/10-count-positive-inputs/README.md) |
| `py.m02.cnt.e08` | write-code | Intermediate | [Count Negative Inputs](exercises/11-count-negative-inputs/README.md) |
| `py.m02.cnt.e09` | write-code | Intermediate | [Average of N Values](exercises/12-average-of-n-values/README.md) |
| `py.m02.cnt.t02` | trace-table | Intermediate | [Trace a Maximum](exercises/13-trace-a-maximum/README.md) |
| `py.m02.cnt.d01` | debug | Advanced | [Fix the Maximum Start](exercises/14-fix-the-maximum-start/README.md) |
| `py.m02.cnt.e10` | write-code | Advanced | [Largest of N Values](exercises/15-largest-of-n-values/README.md) |
| `py.m02.cnt.e11` | write-code | Advanced | [Smallest of N Values](exercises/16-smallest-of-n-values/README.md) |
| `py.m02.cnt.e12` | write-code | Advanced | [Statistics Until Zero](exercises/17-statistics-until-zero/README.md) |
| `py.m02.cnt.w01` | explain | Intermediate | [Explain the Maximum Start](exercises/18-explain-the-maximum-start/README.md) |

## Materials

| Material | File |
| --- | --- |
| Gamma source | [presentation-outline.md](presentation-outline.md) |
| NotebookLM source | [notebooklm-source.md](notebooklm-source.md) |
| Classroom text | [classroom.md](classroom.md) |
| Combined study guide | [study guide](../study-guide.md) |

## How to work

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Divide the problem into small steps. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Print the result. Do not return it. Start the counter or the total before the loop. Do not use `sum()`, `min()`, or `max()`. Do not store the values in a list.
