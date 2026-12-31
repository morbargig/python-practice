# Lists

Lists · implemented

Subject id: `py.m04.lists`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## What you will learn

- Create a list and read an element by index.
- Walk a list, count values, and total values.
- Change the original list, or create a new list, when the task asks for one of those.

## Why it is useful

A group of numbers can sit in one list. Later tasks read one element, count a value, change a value, or build a new list.

## Prerequisites

- For Loops (`py.m02.for-loops`)
- Basic Counters and Accumulators (`py.m02.basic-counters`)
- Parameters and Return (`py.m03.parameters`)

Strings is already published. A string index is useful earlier work. Strings is not listed as a Lists prerequisite in the metadata.

Lists depend on basic counters in Control Flow. They do not depend on Counting Algorithms.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Python features introduced

- A list. See [list](list.md).
- A list index. See [list index](list-index.md).
- List length. See [length](length.md).
- Changing a list. See [change a list](change-list.md).
- A new list. See [new list](new-list.md).

## Explanation

A list stores elements in order. `[4, 7, 2]` is a list. Each number is an element.

An index is the position number. The first index is `0`. An element is the value at that index. A value is not an index. An element is not a position.

```python
numbers = [4, 7, 2]
print(numbers[0])
print(len(numbers))
print(numbers[len(numbers) - 1])
```

This program prints:

```text
4
3
2
```

`numbers[0]` is `4`. `len(numbers)` is `3`. The last index is `2`, so `numbers[2]` is `2`. `numbers[3]` is not allowed.

A `for` loop can walk the elements:

```python
for number in numbers:
    print(number)
```

A list can change in place. `numbers[1] = 9` writes a new value into the same list. `append` adds one element at the end. `pop()` removes the last element.

A string cannot change in place. A list can. Changing the original list is not the same as creating a new list.

```python
kept = []
for number in numbers:
    if number % 2 == 0:
        kept.append(number)
```

`kept` is a new list. `numbers` stays as it was.

A function can take a list as a parameter. It can return a count, or it can return a new list. Print and return stay different.

Teach the index tasks and the count tasks before the sum of even values and the count above the average.

This subject does not sort a list. It does not search with a later algorithm. Negative indexes come later if a later subject needs them.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different numbers from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m04.list.p01` | predict-output | Beginner | [Predict an Element and an Index](exercises/01-predict-an-element-and-an-index/README.md) |
| `py.m04.list.e01` | write-code | Beginner | [Print the First Element](exercises/02-print-the-first-element/README.md) |
| `py.m04.list.e02` | write-code | Easy | [Print the Length](exercises/03-print-the-length/README.md) |
| `py.m04.list.t01` | trace-table | Easy | [Trace a Walk Through a List](exercises/04-trace-a-walk/README.md) |
| `py.m04.list.c01` | complete-code | Easy | [Complete the Last Index](exercises/05-complete-the-last-index/README.md) |
| `py.m04.list.d01` | debug | Intermediate | [Fix the Last Element](exercises/06-fix-the-last-element/README.md) |
| `py.m04.list.e03` | write-code | Easy | [Print Each Element](exercises/07-print-each-element/README.md) |
| `py.m04.list.e04` | write-code | Intermediate | [Count a Target](exercises/08-count-a-target/README.md) |
| `py.m04.list.e05` | write-code | Intermediate | [Replace an Element](exercises/09-replace-an-element/README.md) |
| `py.m04.list.e06` | write-code | Intermediate | [Add and Remove the Last Element](exercises/10-add-and-remove-the-last/README.md) |
| `py.m04.list.w01` | explain | Intermediate | [Explain Value and Index](exercises/11-explain-value-and-index/README.md) |
| `py.m04.list.e07` | write-code | Advanced | [Keep Even Values](exercises/12-keep-even-values/README.md) |
| `py.m04.list.e08` | write-code | Advanced | [Return a Count](exercises/13-return-a-count/README.md) |
| `py.m04.list.e09` | write-code | Advanced | [Sum of Even Values](exercises/14-sum-of-even-values/README.md) |
| `py.m04.list.m01` | combined | Challenge | [List Report](exercises/15-list-report/README.md) |

## What you will build

You will create a list, print one element, print the length, walk the elements, count a target, change the original list, and create a new list.

## How you test

From the repository root:

```bash
python -m pytest practices/04-data-structures/lists
```

A print check shows the input, the expected lines, and the printed lines. A return check shows the expected value and the returned value. An unfinished starter is UNRESOLVED. A wrong result is FAIL.

A passing test checks the values named on the exercise page. It does not prove speed, and it does not prove that every restriction was followed.

## How you know you understood

- You can name the index and the element in `[4, 7, 2][0]`.
- You can say why the last index is `len(numbers) - 1`.
- You can walk a short list by hand and write each element.
- You can change the original list, and you can create a new list.

## Materials

| Material | File |
| --- | --- |
| Study guide | [study-guide.md](study-guide.md) |
| Worked examples | [examples.py](examples.py) |
| List | [list.md](list.md) |
| List index | [list-index.md](list-index.md) |
| Length | [length.md](length.md) |
| Change a list | [change-list.md](change-list.md) |
| New list | [new-list.md](new-list.md) |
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

Some programs print. Some functions return a value. Print and return stay different. Do not use a dictionary, a set, or a tuple.

## עברית

רשימה שומרת איברים לפי הסדר. אינדקס הוא מספר המיקום. האיבר הראשון נמצא באינדקס 0. ערך אינו אינדקס. איבר אינו מיקום. אפשר לשנות את הרשימה המקורית. אפשר גם ליצור רשימה חדשה. שתי הפעולות אינן אותו דבר.
