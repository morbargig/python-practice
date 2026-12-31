# Variables

Variables · implemented

Subject id: `py.m01.variables`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## Learning objectives

- Store a value under a name.
- Choose a name that says what the value is.
- Replace a stored value by assigning again.
- Keep more than one value.
- Trace a value before and after it changes.

## Prerequisites

None. You can start here.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

A variable has a name and a value.

```python
age = 17
print(age + 1)
```

`age` is the name. `17` is the value. The program prints `18`.

The original value stays 17. The printed value is a new result. This subject prints. It does not return.

You can step through the same lines in [Python Tutor](https://pythontutor.com/render.html#code=age%20%3D%2017%0Aprint%28age%20%2B%201%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

A later line can replace the value. `score = 10` stores 10. Then `score = score + 5` stores 15. The name stays `score`.

Choose a name that says what the value is. `score` is clearer than `s`.

Two names can keep two values at the same time. You can print one name more than once. The second print reads the value that is stored now.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.l01.e04` | write-code | Easy | [Calculate Age Next Year](exercises/01-age-next-year/README.md) |
| `py.l01.t01` | trace-table | Beginner | [Trace Age Next Year](exercises/02-trace-next-year/README.md) |
| `py.m01.var.p01` | predict-output | Beginner | [Predict a New Value](exercises/03-predict-a-new-value/README.md) |
| `py.m01.var.e01` | write-code | Easy | [Update a Stored Number](exercises/04-update-a-stored-number/README.md) |
| `py.m01.var.e02` | write-code | Easy | [Keep Two Values](exercises/05-keep-two-values/README.md) |
| `py.m01.var.t01` | trace-table | Easy | [Trace an Update](exercises/06-trace-an-update/README.md) |
| `py.m01.var.w01` | explain | Easy | [Explain a Clear Name](exercises/07-explain-a-clear-name/README.md) |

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
