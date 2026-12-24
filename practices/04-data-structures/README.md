# Data Structures

Module id: `py.m04`.

Status: partial. Strings is implemented. The other subjects stay planned.

Teach a subject when its prerequisites are done. The module number is not the teaching order. The subject ids stay the same when the order changes.

| Subject | Status | Start |
| --- | --- | --- |
| Strings | implemented | [strings](strings/README.md) |
| Lists | planned | Not written yet |
| Tuples | planned | Not written yet |
| Dictionaries | planned | Not written yet |
| Sets | planned | Not written yet |

Shared materials: [study guide](study-guide.md), [notebook](notebook.ipynb).

Do these in the study order. The subject pages are the teaching units.

None of these tasks is an official exam. No exam syllabus has been supplied.

No PDF row maps to Strings. Do not invent an original exercise for this subject.

Lists stay planned. Lists depend on basic counters in Control Flow. They do not depend on Counting Algorithms.

## Difficulty

| Level | Meaning in this subject |
| --- | --- |
| Beginner | Predict a character and an index, or print the first character. |
| Easy | Print the length, trace a walk, complete the last index, or print each character. |
| Intermediate | Fix the last index, count a letter, or explain index and character. |
| Advanced | Build a new string without spaces, or reverse a word by building a new string. |
| Challenge | Join length, first character, last character, and a reversed string. |

Exam readiness is separate. **Practice** means early work. **Lesson check** means a good task at the end of a subject. Neither label means an official exam.

## Study order

1. [Predict a Character and an Index](strings/exercises/01-predict-a-character-and-an-index/README.md)
2. [Print the First Character](strings/exercises/02-print-the-first-character/README.md)
3. [Print the Length](strings/exercises/03-print-the-length/README.md)
4. [Trace a Walk Through a Word](strings/exercises/04-trace-a-walk/README.md)
5. [Complete the Last Index](strings/exercises/05-complete-the-last-index/README.md)
6. [Fix the Last Character](strings/exercises/06-fix-the-last-character/README.md)
7. [Print Each Character](strings/exercises/07-print-each-character/README.md)
8. [Count a Letter](strings/exercises/08-count-a-letter/README.md)
9. [Build a New String Without Spaces](strings/exercises/09-build-without-spaces/README.md)
10. [Explain Index and Character](strings/exercises/10-explain-index-and-character/README.md)
11. [Reverse a Word](strings/exercises/11-reverse-a-word/README.md)
12. [Word Report](strings/exercises/12-word-report/README.md)

## Write code

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.e01 | Beginner | [Print the First Character](strings/exercises/02-print-the-first-character/README.md) |
| py.m04.str.e02 | Easy | [Print the Length](strings/exercises/03-print-the-length/README.md) |
| py.m04.str.e03 | Easy | [Print Each Character](strings/exercises/07-print-each-character/README.md) |
| py.m04.str.e04 | Intermediate | [Count a Letter](strings/exercises/08-count-a-letter/README.md) |
| py.m04.str.e05 | Advanced | [Build a New String Without Spaces](strings/exercises/09-build-without-spaces/README.md) |
| py.m04.str.e06 | Advanced | [Reverse a Word](strings/exercises/11-reverse-a-word/README.md) |

## Predict the output

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.p01 | Beginner | [Predict a Character and an Index](strings/exercises/01-predict-a-character-and-an-index/README.md) |

## Trace table

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.t01 | Easy | [Trace a Walk Through a Word](strings/exercises/04-trace-a-walk/README.md) |

## Find and fix a bug

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.d01 | Intermediate | [Fix the Last Character](strings/exercises/06-fix-the-last-character/README.md) |

## Complete the code

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.c01 | Easy | [Complete the Last Index](strings/exercises/05-complete-the-last-index/README.md) |

## Explain the algorithm

Pytest does not grade these words. Your instructor does.

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.w01 | Intermediate | [Explain Index and Character](strings/exercises/10-explain-index-and-character/README.md) |

## Combined challenge

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m04.str.m01 | Challenge | [Word Report](strings/exercises/12-word-report/README.md) |

## Run the tests

All published Data Structures tests:

```bash
python -m pytest practices/04-data-structures
```

One exercise:

```bash
python -m pytest practices/04-data-structures/strings/exercises/02-print-the-first-character
```

Unfinished starters fail. That failure is expected until you write the program. A loop that does not end fails after a short wait.
