# Functions

Module id: `py.m03`.

Status: partial. Defining Functions is implemented. The other subjects stay planned.

Teach a subject when its prerequisites are done. The module number is not the teaching order.

| Subject | Status | Start |
| --- | --- | --- |
| Defining Functions | implemented | [defining-functions](defining-functions/README.md) |
| Parameters and Return | planned | Not written yet |
| Default Arguments | planned | Not written yet |
| Keyword Arguments | planned | Not written yet |
| Variable-Length Arguments | planned | Not written yet |
| Variable Scope | planned | Not written yet |

Shared materials: [study guide](study-guide.md), [notebook](notebook.ipynb).

Do these in the study order. The subject pages are the teaching units.

None of these tasks is an official exam. No exam syllabus has been supplied.

No PDF row maps to Defining Functions. Do not invent an original exercise for this subject.

## Difficulty

| Level | Meaning in this subject |
| --- | --- |
| Beginner | Define one function and call it once, or predict a short call. |
| Easy | Call one function twice, or call two functions in order. |
| Intermediate | Keep a read inside the function, call one function from another, or fix the indented lines. |
| Advanced | Call a function once for each value in a count, including zero. |
| Challenge | Several functions, a condition, and a counted loop, including an empty count. |

Exam readiness is separate. **Practice** means early work. **Lesson check** means a good task at the end of a subject. Neither label means an official exam.

## Study order

1. [Predict Two Calls](defining-functions/exercises/01-predict-two-calls/README.md)
2. [Print a Welcome](defining-functions/exercises/02-print-a-welcome/README.md)
3. [Call a Function Twice](defining-functions/exercises/03-call-a-function-twice/README.md)
4. [Two Functions in Order](defining-functions/exercises/04-two-functions-in-order/README.md)
5. [Trace the Calls](defining-functions/exercises/05-trace-the-calls/README.md)
6. [Add the Call](defining-functions/exercises/06-add-the-call/README.md)
7. [Fix the Indented Line](defining-functions/exercises/07-fix-the-indented-line/README.md)
8. [Read Inside the Function](defining-functions/exercises/08-read-inside-the-function/README.md)
9. [One Function Calls Another](defining-functions/exercises/09-one-function-calls-another/README.md)
10. [Repeat a Block](defining-functions/exercises/10-repeat-a-block/README.md)
11. [Explain Define and Call](defining-functions/exercises/11-explain-define-and-call/README.md)
12. [Call the Right Message](../../challenges/35-call-the-right-message/README.md)

## Write code

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.e01 | Beginner | [Print a Welcome](defining-functions/exercises/02-print-a-welcome/README.md) |
| py.m03.def.e02 | Easy | [Call a Function Twice](defining-functions/exercises/03-call-a-function-twice/README.md) |
| py.m03.def.e03 | Easy | [Two Functions in Order](defining-functions/exercises/04-two-functions-in-order/README.md) |
| py.m03.def.e04 | Intermediate | [Read Inside the Function](defining-functions/exercises/08-read-inside-the-function/README.md) |
| py.m03.def.e05 | Intermediate | [One Function Calls Another](defining-functions/exercises/09-one-function-calls-another/README.md) |
| py.m03.def.e06 | Advanced | [Repeat a Block](defining-functions/exercises/10-repeat-a-block/README.md) |

## Predict the output

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.p01 | Beginner | [Predict Two Calls](defining-functions/exercises/01-predict-two-calls/README.md) |

## Trace table

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.t01 | Easy | [Trace the Calls](defining-functions/exercises/05-trace-the-calls/README.md) |

## Find and fix a bug

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.d01 | Intermediate | [Fix the Indented Line](defining-functions/exercises/07-fix-the-indented-line/README.md) |

## Complete the code

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.c01 | Easy | [Add the Call](defining-functions/exercises/06-add-the-call/README.md) |

## Explain the algorithm

Pytest does not grade these words. Your instructor does.

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.w01 | Intermediate | [Explain Define and Call](defining-functions/exercises/11-explain-define-and-call/README.md) |

## Combined challenge

| ID | Difficulty | Exercise |
| --- | --- | --- |
| py.m03.def.m01 | Challenge | [Call the Right Message](../../challenges/35-call-the-right-message/README.md) |

## Run the tests

All Defining Functions tests:

```bash
python -m pytest practices/03-functions
```

One exercise:

```bash
python -m pytest practices/03-functions/defining-functions/exercises/02-print-a-welcome
```

The combined challenge:

```bash
python -m pytest challenges/35-call-the-right-message
```

Unfinished starters fail. That failure is expected until you write the program. A loop that does not end fails after a short wait.
