# Type Conversion

Subject id: `py.m01.type-conversion`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- See that input() returns a string.
- Turn a numeric string into an integer with int().
- Tell a joined string from a numeric sum.

## Prerequisites

- [Input and Output](../input-and-output/README.md)
- [Data Types](../data-types/README.md)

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

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.p02` | predict-output | Easy | [Predict Text and a Number](exercises/12-predict-text-and-number/README.md) |
| `py.l01.d01` | debug | Easy | [Fix a Joined Sum](exercises/19-debug-joined-text/README.md) |
| `py.l01.w01` | explain | Easy | [Explain 83 and 11](exercises/25-explain-text-and-number/README.md) |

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
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

Print the result. Do not return it. Do not use a loop or a list.
