# Data Types

Data Types · implemented

Subject id: `py.m01.data-types`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Recognize an integer, a float, a string, and a bool.
- See that quotes mark text.
- Tell a value from its text.
- See that zero and a negative number can be integers.

## Prerequisites

- [Variables](../01-variables/README.md)

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

An integer is a whole number. `17`, `0`, and `-2` are integers.

A float is a number that can have a fraction. `3.5` and `20.0` are floats.

A string is text. `"Ada"` and `"Hello, Python"` are strings. The quotes mark the text. They are not part of the value.

A bool is `True` or `False`. `True` is not the string `"True"`.

`print(4)` and `print("4")` can look the same. The types are different. `4` is an integer. `"4"` is text. `4.0` is a float, so the decimal point is printed.

Do not use a condition or a loop to show a type.

## Names and objects

A value is an object. It has a type.

```python
whole = 4
print(type(whole).__name__)
print(whole)
```

The screen shows `int`, then `4`. `4` is not the exercise value.

Inside `main`, `locals()` is the list of names and the objects they hold at that moment. You may call it while you are learning, so you can see your names. Do not print `locals()` as the answer. The exercises still print the result.

The check reads that list for you. The check grows with the practice:

- Data types: each named value has the right type.
- Variables: the stored values match, including a value before and after it changes.
- A trace: each change is read in order. You print the result, not a line for every step.
- A later result with several names, such as hours, minutes, and seconds: the printed lines and those names are both checked.
- A loop that only prints a sequence: the printed lines are the result. Names are checked when the task names them.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m01.dt.e01` | write-code | Beginner | [Print Four Types](exercises/01-print-four-types/README.md) |
| `py.m01.dt.p01` | predict-output | Beginner | [Predict a Value and Its Text](exercises/02-predict-value-and-text/README.md) |
| `py.m01.dt.t01` | trace-table | Easy | [Trace Four Names](exercises/03-trace-four-names/README.md) |
| `py.m01.dt.d01` | debug | Easy | [Fix a Quoted Number](exercises/04-fix-a-quoted-number/README.md) |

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

Print the result. Do not return it. Do not use a loop or a list.
