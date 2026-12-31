# Type Conversion

Type Conversion · implemented

Subject id: `py.m01.type-conversion`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- See that input() returns a string.
- Turn a numeric string into an integer with int().
- Turn a decimal string into a float with float().
- Turn a number into text with str().
- Tell a joined string from a numeric sum.

## Prerequisites

- [Input and Output](../03-input-and-output/README.md)
- [Data Types](../02-data-types/README.md)

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

`input()` always gives a string. The string `"8"` is not the integer `8`.

```python
print("8" + "3")
print(int("8") + int("3"))
```

The first line prints `83`. The second line prints `11`.

`int()` turns a numeric string into an integer. Convert before you do arithmetic.

You can step through both lines in [Python Tutor](https://pythontutor.com/render.html#code=print%28%228%22%20%2B%20%223%22%29%0Aprint%28int%28%228%22%29%20%2B%20int%28%223%22%29%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

`float("2.5")` is the float `2.5`. Use `float()` when the text may contain a decimal point. `int()` is for a whole number.

`str(8)` is the string `"8"`. `str(8) + str(3)` is `"83"`. That is text, not the sum 11.

These tasks do not use exception handling.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.p02` | predict-output | Easy | [Predict Text and a Number](exercises/01-predict-text-and-number/README.md) |
| `py.l01.d01` | debug | Easy | [Fix a Joined Sum](exercises/02-debug-joined-text/README.md) |
| `py.l01.w01` | explain | Easy | [Explain 83 and 11](exercises/03-explain-text-and-number/README.md) |
| `py.m01.tc.e01` | write-code | Easy | [Read a Decimal](exercises/04-read-a-decimal/README.md) |
| `py.m01.tc.p01` | predict-output | Easy | [Predict str and int](exercises/05-predict-str-and-int/README.md) |
| `py.m01.tc.d01` | debug | Intermediate | [Fix a Decimal Conversion](exercises/06-fix-a-decimal/README.md) |
| `py.m01.tc.c01` | complete-code | Easy | [Complete Text from a Number](exercises/07-complete-text-from-a-number/README.md) |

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
