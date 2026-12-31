# Strings

Strings · implemented

Subject id: `py.m04.strings`.

Status: implemented.

A teacher can use this subject for one classroom session, combine it with other subjects in one session, or spread it across sessions. The subject id does not change when the teaching order changes.

## What you will learn

- Read one character from a string.
- Walk the characters with a loop.
- Build a new string when the task asks for one.

## Why it is useful

A name, a word, and a line of text are strings. Many later tasks read one character, count a letter, or build new text.

## Prerequisites

- For Loops (`py.m02.for-loops`)
- Type Conversion (`py.m01.type-conversion`)

A counter from Basic Counters and Accumulators is useful when a task counts a letter. That subject is already published. It is not listed as a Strings prerequisite in the metadata.

## Learning paths

- Algorithmic exam preparation: required.
- Professional Python development: required.
- Expert algorithms track: required.

## Python features introduced

- A character. See [character](character.md).
- A string index. See [string index](string-index.md).
- `len()`. See [length](length.md).
- A new string. See [new string](new-string.md).

## Explanation

A string is text. `"code"` is a string. Each letter is a character.

An index is the position number. The first index is `0`. A character is the value at that index. An index is not a character.

```python
word = "code"
print(word[0])
print(len(word))
print(word[len(word) - 1])
```

This program prints:

```text
c
4
e
```

`word[0]` is `c`. `len(word)` is `4`. The last index is `3`, so `word[3]` is `e`. `word[4]` is not allowed.

A `for` loop can walk the characters:

```python
for character in "code":
    print(character)
```

That loop prints `c`, then `o`, then `d`, then `e`.

A string cannot be changed in place. To make different text, build a new string. Start with `""`. Add one character at a time with `+`. The original string stays as it was.

This subject prints. It does not return a result. It does not use a list. It does not use a slice to reverse a string. Negative indexes come later if a later subject needs them.

## Working examples

Run [examples.py](examples.py) from this folder.

The shared notebook is [notebook.ipynb](../notebook.ipynb). It uses different words from the exercises.

## Exercises

| ID | Activity | Difficulty | Exercise |
| --- | --- | --- | --- |
| `py.m04.str.p01` | predict-output | Beginner | [Predict a Character and an Index](exercises/01-predict-a-character-and-an-index/README.md) |
| `py.m04.str.e01` | write-code | Beginner | [Print the First Character](exercises/02-print-the-first-character/README.md) |
| `py.m04.str.e02` | write-code | Easy | [Print the Length](exercises/03-print-the-length/README.md) |
| `py.m04.str.t01` | trace-table | Easy | [Trace a Walk Through a Word](exercises/04-trace-a-walk/README.md) |
| `py.m04.str.c01` | complete-code | Easy | [Complete the Last Index](exercises/05-complete-the-last-index/README.md) |
| `py.m04.str.d01` | debug | Intermediate | [Fix the Last Character](exercises/06-fix-the-last-character/README.md) |
| `py.m04.str.e03` | write-code | Easy | [Print Each Character](exercises/07-print-each-character/README.md) |
| `py.m04.str.e04` | write-code | Intermediate | [Count a Letter](exercises/08-count-a-letter/README.md) |
| `py.m04.str.e05` | write-code | Advanced | [Build a New String Without Spaces](exercises/09-build-without-spaces/README.md) |
| `py.m04.str.w01` | explain | Intermediate | [Explain Index and Character](exercises/10-explain-index-and-character/README.md) |
| `py.m04.str.e06` | write-code | Advanced | [Reverse a Word](exercises/11-reverse-a-word/README.md) |
| `py.m04.str.m01` | combined | Challenge | [Word Report](exercises/12-word-report/README.md) |

## What you will build

You will read a string, print one character, print the length, walk the characters, count a letter, and build a new string.

## How you test

From the repository root:

```bash
python -m pytest practices/04-data-structures/strings
```

A print check shows the input, the expected lines, and the printed lines. An unfinished starter is UNRESOLVED. A wrong printed line is FAIL.

A passing test checks the values named on the exercise page. It does not prove speed, and it does not prove that every restriction was followed.

## How you know you understood

- You can name the index and the character in `"code"[0]`.
- You can say why the last index is `len(word) - 1`.
- You can walk a short word by hand and write each character.
- You can build a new string and leave the original string unchanged.

## Materials

| Material | File |
| --- | --- |
| Study guide | [study-guide.md](study-guide.md) |
| Worked examples | [examples.py](examples.py) |
| Character | [character.md](character.md) |
| String index | [string-index.md](string-index.md) |
| Length | [length.md](length.md) |
| New string | [new-string.md](new-string.md) |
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

Write the program inside `main()`. Print the result. Do not return it. Do not use a list.

## עברית

מחרוזת היא טקסט. אינדקס הוא מספר המיקום. התו הראשון נמצא באינדקס 0. ערך אינו אינדקס. תו אינו מיקום. אורך המחרוזת הוא מספר התווים. האינדקס האחרון הוא האורך פחות 1. מחרוזת אינה משתנה במקום. כשהמשימה מבקשת טקסט חדש, בונים מחרוזת חדשה.
