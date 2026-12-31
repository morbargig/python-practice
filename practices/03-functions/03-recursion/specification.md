# py.m14.recursion — Recursion

| | |
| --- | --- |
| Status | implemented |
| Lesson | Functions, published subject. The subject id stays py.m14.recursion. |
| Prerequisites | py.m03.parameters, py.m02.for-loops, py.m02.while-loops, py.m04.lists |

## Learning objectives

1. Write a function that calls itself.
2. Write the base case.
3. Trace the calls on a small input.
4. Return a value from a recursive function.
5. Walk a list with recursion and an index.
6. Predict printed lines and returned values from unfamiliar recursive code.
7. Trace call order and return order.
8. Explain what a recursive function does.
9. Find a bug in a recursive function and write a corrected function.

## Difficulty

| Level | Why |
| --- | --- |
| Beginner | Print a countdown, return a sum to n, predict a short print order, or name a base case. |
| Easy | Return a factorial, count list elements, trace a short call or return table, or fix a missing base case. |
| Intermediate | Add list elements, count a target, trace digits or an index, or fix a missing return or index step. |
| Advanced | Trace two functions, explain a Boolean or adjacent check, or compare two similar implementations. |
| Challenge | Explain a helper with a running total, or write a short function from a trace. |

Exam readiness is Practice or Lesson check. Neither label is an official exam. No syllabus has been supplied.

## Activities

| Activity | Count | Why this count |
| --- | --- | --- |
| write-code | 7 | The first six writing tasks, plus one short function written from a trace. |
| predict-output | 12 | Print order, returned values, base cases, and stop conditions. |
| trace-table | 4 | Call order, return order, an index walk, and two cooperating functions. |
| explain | 6 | Purpose, parameters, Boolean results, adjacent checks, and helpers. |
| debug | 4 | Missing base case, missing return, index step, and wrong condition. |
| complete-code | 3 | Missing base case, missing recursive step, and a helper count. |

The first six tasks move from a printed countdown to a returned number, then to a list walk. The later tasks emphasize reading and tracing. Four tasks ask the student to complete, fix, or write code. No task was added only to reach a number.

## Out of scope

Trees, backtracking, and dynamic programming stay later. Digit recursion is used in reading and tracing. Optional extra tracing is on the exam-style practice page. That page has no answer key.

## Checks

Public tests check printed lines or returned values. They do not prove that the student used recursion. The instructor checks that restriction.

Explain exercises print structured answers and also keep `answer.md`. Pytest checks the structured lines and checks that the explanation placeholder is gone. The instructor reads the words.

Public tests store the expected values. Those values are not hidden.

Temporary reference programs are not stored in this repository.

The locked examples live in `lesson-contract.md`.

## MAHAT alignment

On 31 December 2026 the official archive page `https://data.labor.gov.il/Mahat/mahat_tests_search.aspx` did not return a usable paper list. Secondary indexes were used only to observe question style:

- https://www.guyai.co.il/mahat/algorithms-python-97103 lists questionnaire 97103 sessions from 2023 summer A through 2026 summer A.
- https://www.divici.co.il/mahat/software/python/questions/ lists recursion titles for 2024 spring A question 14, 2024 spring B question 14, 2024 summer A question 14, 2024 summer B question 14, 2025 summer A questions 7 and 10, 2026 spring A question 10, and 2026 spring B question 10.

Those titles and the published subject notes show a common pattern: trace a given recursive function, say what it does, follow a helper or an index, and sometimes write one new recursive function. The 30 new exercises are original practice in that shape. They are not claimed as official examination questions. This repository does not copy the papers.
