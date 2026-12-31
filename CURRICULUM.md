# Curriculum

Students learn to understand a problem, name the input and the output, design the steps, and then write code. Python syntax is the tool. The exam habit is one path. Professional Python is the other path.

The ids and the order live in [curriculum/metadata/curriculum.json](curriculum/metadata/curriculum.json). The PDF map lives in [curriculum/metadata/source-map.json](curriculum/metadata/source-map.json). If this page and the metadata disagree on an id, follow the metadata.

Terms are locked in [curriculum/glossary.md](curriculum/glossary.md).

## How the course is organized

A module is a folder. A subject inside it is the teaching unit. Subject ids stay the same when a teacher changes the session plan.

One subject can fill one classroom session. Several subjects can share a session. One subject can run across sessions.

The recommended order follows prerequisites. It does not follow the module number alone. Lists are in module 04 and depend on basic counters in module 02. They do not depend on the counting algorithms in module 05.

## Paths

| Path | Who it is for | Page |
| --- | --- | --- |
| Algorithmic exam preparation | Problem solving, tracing, numbers, lists, matrices, and grids | [path](paths/algorithmic-exam/README.md) |
| Professional Python development | Language features, functions, objects, files, tests, and logging | [path](paths/professional-python/README.md) |
| Expert algorithms | A separate track after the exam subjects it needs | [path](paths/expert-algorithms/README.md) |

Strings and lists are required on both the exam path and the professional path.

Tuples, dictionaries, and sets are required on the professional path. They are optional on the exam path. They are not prerequisites for the mapped exam exercises. Restrictions inside an original exercise stay as written. Some of those exercises forbid a dictionary or a set.

## Python Basics — published

[Python Basics](practices/01-python-basics/README.md) covers:

- Variables
- Integers, floats, and strings
- `input()` and `print()`
- `int()` conversion
- `+`, `-`, `*`, and `/`
- `//` and `%`
- Naming input and output before coding

Print and return stay different. Python Basics prints.

The module uses seven activity types: write code, predict the output, complete a trace table, find and fix a bug, complete missing code, explain an algorithm, and solve a combined challenge. The study order is on the [module page](practices/01-python-basics/README.md).

## Difficulty

Use Beginner, Easy, Intermediate, Advanced, or Challenge.

Expert names the expert track. It is not a difficulty level.

The source map keeps the PDF label in `pdfLevel` and the older repository label in `proposedDifficulty`. Twenty-four rows still say Exam Level. That label is not a verified official exam classification. Do not copy it onto a student page.

Exam readiness on a published task is Practice or Lesson check. Neither label is an official exam. No exam syllabus has been supplied.

## Control Flow — published

[Control Flow](practices/02-control-flow/README.md) covers comparisons, conditions, `for`, `while`, nested loops, and basic counters and accumulators. The programs print. They do not return a result. They do not use lists.

The original PDF tasks for this module stay planned. Their original problem text is not stored in this repository.

## Functions — Defining Functions and Parameters and Return published

[Functions](practices/03-functions/README.md) starts with Defining Functions. A function is a named block of steps. You define it, then you call it. Those programs print. They do not return a value. They do not pass a value into a function.

[Parameters and Return](practices/03-functions/parameters-and-return/README.md) passes a value into a function and returns a value. Print and return stay different. Python Basics still prints.

Default arguments, keyword arguments, variable-length arguments, and variable scope stay planned.

## Strings — published

[Strings](practices/04-data-structures/strings/README.md) reads one character, walks the characters with a loop, and builds a new string when the task asks for one. The programs print. They do not use lists. No PDF row maps to this subject.

## Lists — published

[Lists](practices/04-data-structures/lists/README.md) creates a list, reads an element by index, walks the list, counts or totals values, changes the original list, and creates a new list. Some functions return a value. Print and return stay different. Lists depend on basic counters. They do not depend on Counting Algorithms. Eight PDF rows map to this subject. Those rows stay planned because their original problem text is not stored in this repository.

Tuples, dictionaries, and sets stay planned.

## Recursion — published

[Recursion](practices/14-expert-algorithms/recursion/README.md) writes a function that calls itself, writes the base case, traces a small input, returns a value, and walks a list with an index. Later exercises predict, trace, and explain unfamiliar recursive code. Recursion stays in module 14. The other Expert Algorithms subjects stay planned. Expert is the track name. It is not a difficulty level. No PDF row maps to this subject.

## Modules still planned

| ID | Module |
| --- | --- |
| py.m04 | [Data Structures](practices/04-data-structures/README.md) — Strings and Lists published; the other subjects stay planned |
| py.m05 | [Algorithmic Thinking](practices/05-algorithmic-thinking/README.md) |
| py.m06 | [List Algorithms](practices/06-list-algorithms/README.md) |
| py.m07 | [Advanced Algorithms](practices/07-advanced-algorithms/README.md) |
| py.m08 | [Matrices](practices/08-matrices/README.md) |
| py.m09 | [Grid Algorithms](practices/09-grid-algorithms/README.md) |
| py.m10 | [Object-Oriented Programming](practices/10-object-oriented-programming/README.md) |
| py.m11 | [Advanced Python](practices/11-advanced-python/README.md) |
| py.m12 | [Practical Python](practices/12-practical-python/README.md) |
| py.m13 | [Professional Python](practices/13-professional-python/README.md) |
| py.m14 | [Expert Algorithms](practices/14-expert-algorithms/README.md) — Recursion published; the other subjects stay planned |

Defining Functions, Parameters and Return, Strings, Lists, and Recursion are published. Each remaining planned subject is listed on its module page and in the curriculum metadata. It has no exercises yet. The 90 PDF exercises stay planned. Control Flow is published, and its mapped PDF rows are still planned. Lists is published, and its mapped PDF rows are still planned. No PDF row maps to Defining Functions, Parameters and Return, or Strings.

Do not treat this course as the official exam until the instructor provides that syllabus.
