# Defining Functions

Defining Functions · implemented

Subject id: `py.m03.defining`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder name is the subject slug. It is not a module number.

## Learning objectives

- Name a block of steps.
- Call that block.
- Keep the steps of the function together.

## Prerequisites

Conditions (`py.m02.conditions`), for loops (`py.m02.for-loops`), while loops (`py.m02.while-loops`), nested loops (`py.m02.nested-loops`), and arithmetic (`py.m01.arithmetic`).

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Explanation

A function is a named block of steps. You define it once. You call it when you want those steps to run.

```python
def print_tea():
    print("Tea")


def print_order():
    print_tea()
    print("Cup")


def main():
    print_order()
    print_order()


if __name__ == "__main__":
    main()
```

`def` defines the function. The name is `print_tea`. The parentheses are empty. The indented lines are the steps. Defining the function does not print. The call `print_tea()` runs the steps.

`main` starts the calls. Write each function above `main`. This program prints:

```text
Tea
Cup
Tea
Cup
```

The second call runs the same steps again. You do not copy the lines.

A line that is not indented is not part of the function. Python runs that line when it reads the file.

Print writes a line on the screen. Return gives a value back from a function. This subject prints. It does not return. Passing a value into a function comes in the next subject. The parentheses stay empty.

You can step through a short call in [Python Tutor](https://pythontutor.com/render.html#code=def%20print_tea%28%29%3A%0A%20%20%20%20print%28%22Tea%22%29%0A%0Aprint%28%22Begin%22%29%0Aprint_tea%28%29%0A&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=3&rawInputLstJSON=%5B%5D&textReferences=false).

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different words from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m03.def.p01` | predict-output | Beginner | [Predict Two Calls](exercises/01-predict-two-calls/README.md) |
| `py.m03.def.e01` | write-code | Beginner | [Print a Welcome](exercises/02-print-a-welcome/README.md) |
| `py.m03.def.e02` | write-code | Easy | [Call a Function Twice](exercises/03-call-a-function-twice/README.md) |
| `py.m03.def.e03` | write-code | Easy | [Two Functions in Order](exercises/04-two-functions-in-order/README.md) |
| `py.m03.def.t01` | trace-table | Easy | [Trace the Calls](exercises/05-trace-the-calls/README.md) |
| `py.m03.def.c01` | complete-code | Easy | [Add the Call](exercises/06-add-the-call/README.md) |
| `py.m03.def.d01` | debug | Intermediate | [Fix the Indented Line](exercises/07-fix-the-indented-line/README.md) |
| `py.m03.def.e04` | write-code | Intermediate | [Read Inside the Function](exercises/08-read-inside-the-function/README.md) |
| `py.m03.def.e05` | write-code | Intermediate | [One Function Calls Another](exercises/09-one-function-calls-another/README.md) |
| `py.m03.def.e06` | write-code | Advanced | [Repeat a Block](exercises/10-repeat-a-block/README.md) |
| `py.m03.def.w01` | explain | Intermediate | [Explain Define and Call](exercises/11-explain-define-and-call/README.md) |
| `py.m03.def.m01` | combined | Challenge | [Call the Right Message](../../../challenges/35-call-the-right-message/README.md) |

## Materials

| Material | File |
| --- | --- |
| Study guide | [study guide](../study-guide.md) |
| Worked examples | [examples.py](examples.py) |
| Gamma source | [presentation-outline.md](presentation-outline.md) |
| NotebookLM source | [notebooklm-source.md](notebooklm-source.md) |
| Classroom text | [classroom.md](classroom.md) |
| Homework | [homework.md](homework.md) |
| Assessment | [assessment.md](assessment.md) |
| Instructor specification | [specification.md](specification.md) |
| Shared notebook | [notebook.ipynb](../notebook.ipynb) |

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

Print the result. Do not return it. Do not pass a value into a function. Do not use a list.

## How you test

From the repository root:

```bash
python -m pytest practices/03-functions/01-defining-functions
```
