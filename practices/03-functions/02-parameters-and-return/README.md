# Parameters and Return

Subject id: `py.m03.parameters`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

The folder number is the teaching order inside Functions. The subject id stays the same if a later edit renumbers the folder.

## What you will learn

- Pass a value into a function.
- Return a value from a function.
- Tell print from return.

## Why it is useful

A function can do the same work for different values. The caller can keep the returned value and use it later. A printed line is only on the screen.

## Prerequisites

Defining Functions (`py.m03.defining`).

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Python features introduced

- A parameter in `def`. See [parameter](parameter.md).
- An argument in a call.
- `return`. See [return](return-value.md).

## Explanation

Defining Functions used empty parentheses. This subject puts a value in the call.

A **parameter** is a name in the definition. An **argument** is the value in the call.

```python
def add(left, right):
    return left + right


def show(text):
    print(text)


def main():
    show("Start")
    total = add(2, 3)
    print(total)
    print(add(0, 0))


if __name__ == "__main__":
    main()
```

`add` has two parameters, `left` and `right`. The call `add(2, 3)` stores `2` in `left` and `3` in `right`.

`return left + right` gives `5` back to the caller. It does not write a line by itself. `main` stores that value in `total`, then prints `5`.

`show("Start")` prints `Start`. The call gives back `None`.

This program prints:

```text
Start
5
0
```

Print writes a line on the screen. Return gives a value back from a function. They are different steps.

A public test can call your function and compare the returned value. Several calls check several inputs. A function that prints the answer and returns nothing fails that check, because the returned value is `None`.

You can step through a short call in [Python Tutor](https://pythontutor.com/visualize.html#mode=edit).

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different words from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m03.param.p01` | predict-output | Beginner | [Predict Print and Return](exercises/01-predict-print-and-return/README.md) |
| `py.m03.param.e01` | write-code | Beginner | [Return a Doubled Number](exercises/02-return-a-doubled-number/README.md) |
| `py.m03.param.e02` | write-code | Easy | [Add Two Values](exercises/03-add-two-values/README.md) |
| `py.m03.param.t01` | trace-table | Easy | [Trace a Returned Sum](exercises/04-trace-a-returned-sum/README.md) |
| `py.m03.param.c01` | complete-code | Easy | [Complete the Return](exercises/05-complete-the-return/README.md) |
| `py.m03.param.d01` | debug | Intermediate | [Fix Print Instead of Return](exercises/06-fix-print-instead-of-return/README.md) |
| `py.m03.param.e03` | write-code | Intermediate | [Return a Sign Label](exercises/07-return-a-sign-label/README.md) |
| `py.m03.param.e04` | write-code | Intermediate | [One Function Uses Another](exercises/08-one-function-uses-another/README.md) |
| `py.m03.param.e05` | write-code | Advanced | [Read, Call, and Print](exercises/09-read-call-and-print/README.md) |
| `py.m03.param.w01` | explain | Intermediate | [Explain Print and Return](exercises/10-explain-print-and-return/README.md) |
| `py.m03.param.m01` | combined | Challenge | [Bill with a Function](exercises/11-bill-with-a-function/README.md) |

## What you will build

You will write functions that take arguments and return a value. Some programs also read input in `main` and print the returned value.

## How you test

From the repository root:

```bash
python -m pytest practices/03-functions/02-parameters-and-return
```

A return check calls your function. It shows the expected value and the returned value. An unfinished starter is UNRESOLVED. A wrong returned value is FAIL.

A passing test checks the values named on the exercise page. It does not prove speed, and it does not prove that every restriction was followed.

## How you know you understood

- You can name the parameter and the argument in a short call.
- You can say what a call returns, and what it prints.
- You can trace `add(2, 5)` by hand and write the returned value.

## Materials

| Material | File |
| --- | --- |
| Study guide | [study-guide.md](study-guide.md) |
| Worked examples | [examples.py](examples.py) |
| Parameter | [parameter.md](parameter.md) |
| Return | [return-value.md](return-value.md) |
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

Write the function named on the exercise page. Keep the signature. Do not use a list. Do not give a parameter a default value. That tool comes later.
