# For Loops

For Loops · implemented

Subject id: `py.m02.for-loops`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Repeat a step a known number of times.
- Walk a range of integers.
- Name the value that changes on each pass.
- Use start, stop, and step.
- Walk forward and backward.
- Put a condition inside a loop.

## Prerequisites

Conditions, subject `py.m02.conditions`.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.for.p01` | predict-output | Beginner | [Predict a Range](exercises/01-predict-a-range/README.md) |
| `py.m02.for.e01` | write-code | Easy | [Print 1 to N](exercises/02-print-1-to-n/README.md) |
| `py.m02.for.e02` | write-code | Easy | [Print N to 1](exercises/03-print-n-to-1/README.md) |
| `py.m02.for.t01` | trace-table | Easy | [Trace a Loop](exercises/04-trace-a-loop/README.md) |
| `py.m02.for.c01` | complete-code | Easy | [Complete a Range](exercises/05-complete-a-range/README.md) |
| `py.m02.for.d01` | debug | Easy | [Fix the Stop Value](exercises/06-fix-the-stop-value/README.md) |
| `py.m02.for.e03` | write-code | Easy | [Print Even Numbers](exercises/07-print-even-numbers/README.md) |
| `py.m02.for.e04` | write-code | Easy | [Print Odd Numbers](exercises/08-print-odd-numbers/README.md) |
| `py.m02.for.e05` | write-code | Intermediate | [Print Multiples](exercises/09-print-multiples/README.md) |
| `py.m02.for.e06` | write-code | Intermediate | [Multiplication Table](exercises/10-multiplication-table/README.md) |
| `py.m02.for.e07` | write-code | Intermediate | [Numbers Divisible by K](exercises/11-numbers-divisible-by-k/README.md) |
| `py.m02.for.e08` | write-code | Intermediate | [Loop and Condition](exercises/12-loop-and-condition/README.md) |
| `py.m02.for.w01` | explain | Easy | [Explain Stop and Step](exercises/13-explain-stop-and-step/README.md) |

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

Print the result. Do not return it. Use `for` and `range()`. Do not use a counter total yet. Printing a value is not the same as adding it.
