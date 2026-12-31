# Conditions

Conditions · implemented

Subject id: `py.m02.conditions`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Control Flow. The subject id stays the same if a later edit renumbers the folder.

## Learning objectives

- Choose one branch with if.
- Add another branch with else.
- Test more than one case with elif.
- Combine tests with and, or, and not.
- Check a boundary, including the equal value.
- Keep branches mutually exclusive when only one label is allowed.

## Prerequisites

Comparisons, subject `py.m02.comparisons`. Remainder comes from Integer Division.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

A condition chooses a branch.

```python
number = -3
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

`if` runs its branch when the test is True. `elif` is tested only when the earlier test is False. `else` runs when every test above it is False. This program prints `Negative`.

`and` is True only when both tests are True. `or` is True when at least one test is True. `not` flips a Boolean.

A boundary needs care. `score >= 60` includes 60. `score > 60` does not.

When one score needs one label, the branches must be mutually exclusive. Separate `if` tests can all match. `elif` stops that.

This subject prints. It does not return.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m02.cond.p01` | predict-output | Beginner | [Predict One Branch](exercises/01-predict-one-branch/README.md) |
| `py.m02.cond.e01` | write-code | Easy | [Positive, Negative, or Zero](exercises/02-positive-negative-or-zero/README.md) |
| `py.m02.cond.e02` | write-code | Easy | [Even or Odd](exercises/03-even-or-odd/README.md) |
| `py.m02.cond.c01` | complete-code | Easy | [Complete the Else](exercises/04-complete-the-else/README.md) |
| `py.m02.cond.e03` | write-code | Easy | [Largest of Two](exercises/05-largest-of-two/README.md) |
| `py.m02.cond.e04` | write-code | Easy | [Smallest of Two](exercises/06-smallest-of-two/README.md) |
| `py.m02.cond.t01` | trace-table | Easy | [Trace a Boundary](exercises/07-trace-a-boundary/README.md) |
| `py.m02.cond.e05` | write-code | Easy | [Number Inside a Range](exercises/08-number-inside-a-range/README.md) |
| `py.m02.cond.e06` | write-code | Intermediate | [Largest of Three](exercises/09-largest-of-three/README.md) |
| `py.m02.cond.e07` | write-code | Intermediate | [Grade Classification](exercises/10-grade-classification/README.md) |
| `py.m02.cond.e08` | write-code | Intermediate | [Divisible by Both](exercises/11-divisible-by-both/README.md) |
| `py.m02.cond.d01` | debug | Intermediate | [Fix Overlapping Conditions](exercises/12-fix-overlapping-conditions/README.md) |
| `py.m02.cond.e09` | write-code | Intermediate | [Triangle Check](exercises/13-triangle-check/README.md) |
| `py.m02.cond.w01` | explain | Intermediate | [Explain One Label](exercises/14-explain-one-label/README.md) |
| `py.m02.cond.e10` | write-code | Advanced | [Leap Year](exercises/15-leap-year/README.md) |
| `py.m02.cond.e11` | write-code | Advanced | [Shopping Discount](exercises/16-shopping-discount/README.md) |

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

Print the result. Do not return it. Print one result for the branch you choose. Do not use a loop.
