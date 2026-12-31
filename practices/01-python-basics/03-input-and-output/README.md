# Input and Output

Input and Output · implemented

Subject id: `py.m01.input-output`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Print one line with print().
- Print more than one value on one line.
- Read one line with input().
- Read more than one line.
- Call input() with empty parentheses.

## Prerequisites

- [Variables](../01-variables/README.md)
- [Data Types](../02-data-types/README.md)

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

`print` writes a value, then ends the line.

```python
print("Hello, Python")
```

The screen shows `Hello, Python`.

`input()` reads one line and gives you a string.

```python
name = input()
print("Hello, " + name)
```

If the line is `Ada`, the program prints `Hello, Ada`.

Call `input()` with no text inside the parentheses. Text inside `input()` is also printed. The tests expect only the result.

Each value is on its own line. These programs print the result. They do not return it.

`print("red", "blue")` writes `red blue` on one line. The comma puts one space between the values.

Two values need two calls to `input()`. Each call reads one line. A city such as `Tel Aviv` is one line when it contains a space.

A message inside `input("Name: ")` is printed too. These exercises call `input()` with empty parentheses.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.e01` | write-code | Beginner | [Print a Message](exercises/01-print-a-message/README.md) |
| `py.l01.e02` | write-code | Beginner | [Read and Print a Name](exercises/02-read-and-print-a-name/README.md) |
| `py.l01.p01` | predict-output | Beginner | [Predict Two Printed Lines](exercises/03-predict-two-lines/README.md) |
| `py.m01.io.e01` | write-code | Beginner | [Print Two Values](exercises/04-print-two-values/README.md) |
| `py.m01.io.p01` | predict-output | Easy | [Predict a Space](exercises/05-predict-a-space/README.md) |
| `py.m01.io.e02` | write-code | Easy | [Read Two Lines](exercises/06-read-two-lines/README.md) |
| `py.m01.io.d01` | debug | Easy | [Fix an Input Prompt](exercises/07-fix-an-input-prompt/README.md) |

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
