# While Loops

While Loops · implemented

Subject id: `py.m02.while-loops`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Repeat while a condition stays true.
- Stop when the condition becomes false.
- Update the value that the condition tests.
- Recognize an infinite loop.
- Stop input at a sentinel value.

## Prerequisites

Conditions, subject `py.m02.conditions`. For Loops is the counted-loop partner. It is not required before this subject, but the study order teaches it first.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.while.p01` | predict-output | Easy | [Predict a While Loop](exercises/01-predict-a-while-loop/README.md) |
| `py.m02.while.e01` | write-code | Easy | [Count Up](exercises/02-count-up/README.md) |
| `py.m02.while.e02` | write-code | Easy | [Countdown](exercises/03-countdown/README.md) |
| `py.m02.while.t01` | trace-table | Easy | [Trace the Counter](exercises/04-trace-the-counter/README.md) |
| `py.m02.while.c01` | complete-code | Easy | [Complete the Condition](exercises/05-complete-the-condition/README.md) |
| `py.m02.while.e03` | write-code | Easy | [Multiples Until a Limit](exercises/06-multiples-until-a-limit/README.md) |
| `py.m02.while.d01` | debug | Intermediate | [Fix an Infinite Loop](exercises/07-fix-an-infinite-loop/README.md) |
| `py.m02.while.e04` | write-code | Intermediate | [Read Until Zero](exercises/08-read-until-zero/README.md) |
| `py.m02.while.e05` | write-code | Intermediate | [Read Until Valid](exercises/09-read-until-valid/README.md) |
| `py.m02.while.e06` | write-code | Intermediate | [Repeat Until the Target](exercises/10-repeat-until-target/README.md) |
| `py.m02.while.e07` | write-code | Advanced | [Convert a Counted Loop](exercises/11-convert-a-counted-loop/README.md) |
| `py.m02.while.w01` | explain | Easy | [Compare For and While](exercises/12-compare-for-and-while/README.md) |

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

Print the result. Do not return it. Update the value that the condition tests. A loop that never changes that value does not end.
