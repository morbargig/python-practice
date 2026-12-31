# Feedback prototype

Trace Age Next Year (`py.l01.t01`) is the first prototype. Trace the Calls (`py.m03.def.t01`) is the second. Parameters and Return uses a hint and a review line on its public tests. The other earlier published exercises keep their current tests. Do not copy the new failure text into another earlier exercise until the instructor approves it.

## 1. Repository audit

Published work is Python Basics, Control Flow, and Defining Functions. The canonical ids and the prerequisite order are in [curriculum.json](metadata/curriculum.json). Starters still raise `NotImplementedError`. This repository does not store solutions.

What already works:

- Each exercise has a page, a starter, and a public test.
- Python Basics and Control Flow programs print. Defining Functions prints from a call. Those programs do not return a value.
- After data types, a test may also read the names stored in `main`. Students do not call `locals()`. The inspector in [inspect_main.py](../tests/inspect_main.py) reads the frame's local names. It does not call `locals()`.
- [validate.yml](../.github/workflows/validate.yml) is repository integrity. It checks structure, links, examples, helper tests, and unfinished starters. It stays green while the starters are unfinished. It does not grade a finished student folder.
- [exercise-tests.yml](../.github/workflows/exercise-tests.yml) grades a submission on `student/answers`, on a pull request into that branch, or when an instructor starts it. It does not run on the teaching branch. A starter fails there until the program is written. A wrong program fails there too.
- Explain tasks are quizzes. Students start the quiz with `python scripts/run_quiz.py`. Pytest grades the choices in `answers.json`.
- The nine steps, the glossary, and the activity types are consistent.

Weaknesses this prototype answers:

- A failure showed the input, the expected text, and the actual text. It did not name the check, give a hint, or name what to review.
- The starter said to write inside `main()`. It did not mark the lines the student may edit.
- The shared helper had no tests of its own.

Weaknesses left for a later approval:

- A public test does not prove that a Python Basics program avoided a loop or a list. The instructor still reviews restrictions.
- A trace can store `18` directly. The test sees the value. It does not see whether the student wrote `age + 1`. The instructor reviews the expression.
- `scripts/check_unfinished_starters.py` runs Python Basics and Control Flow. It does not run the Defining Functions suite. Structure validation still requires `NotImplementedError` in those starters.
- The time limit stops a long run. It is not a security sandbox. Student code runs in a separate process with no course credentials and no GitHub token. That is the current boundary. Print checks and return checks both use that process boundary.
- [PROGRESS.md](../PROGRESS.md) is a checklist. A checked box means the test passed. It does not record an explanation.

`student/answers` still has an older Trace Age Next Year program. That program prints three labeled lines. The published test expects one printed integer and the stored names. This prototype does not change that old branch.

## 2. Learning workflow

The nine steps stay the method for every exercise. The prototype page adds the missing student questions:

1. Read the Variables page and the exercise.
2. Predict the age-4 example. It prints `5`.
3. Open `exercise.py`.
4. Edit only the lines between the two `STUDENT CODE` comments.
5. Run `python exercise.py` from the exercise folder.
6. Run the pytest command on the exercise page.
7. Read the check name, the expected result, the actual result, the hint, and the review line.
8. Compare the two results. The hint does not name the mistake.
9. Answer the two reflection questions. Pytest does not read them.
10. Mark the progress box after the test passes, then explain the trace to the instructor.

The same `python` and `pytest` commands work on Windows, macOS, and Linux. In Colab, paste the file into a cell and call `main()`.

## 3. Progressive testing strategy

Use the contract the subject already teaches.

| Subject | What a public test checks | Helper |
| --- | --- | --- |
| Variables and the rest of Python Basics | Printed lines. After data types, selected names in `main`. | `expect_output`, `expect_program` |
| Control Flow | Printed lines, several cases, boundaries. | `expect_output` |
| Defining Functions | Printed lines from a call. | `expect_output` |
| Explain tasks | The quiz choices are correct. | `expect_quiz` |

Parameters and Return is the first subject that checks a returned value. Later subjects can add exceptions, files, and object state when the instructor approves those subjects. Do not add those checks to an earlier exercise.

Five different questions stay separate:

- A public test can check behavior.
- Restrictions, readable structure, and the student's explanation stay with the instructor when the test cannot see them.
- A passing test does not prove speed or mastery.

## 4. File structure

Keep one student file for a Python Basics exercise.

```text
exercise.py         the program, with the edit region inside main()
test_exercise.py    the public tests
README.md           the task, the region, the failure shape, the reflection
tests/support.py    the shared checks
tests/test_feedback.py
                    tests of the helper, using stand-in programs
```

Do not add a second implementation file for this prototype. Do not add a solution file.

## 5. Feedback design

A failure with study notes has this shape:

```text
Checked: what this test asked for
Result: failed.

The expected result and the actual result.

Hint: a reminder that does not name the cause
Review: the idea and the page to open
```

Pass `checked`, `hint`, and `review` only from Trace Age Next Year and Trace the Calls. Omit them and the old message stays the same.

`expect_student_region` is a second test. It asks for the two comment lines inside `main()`, and for the `if __name__` block that calls `main()`. A correct program can still fail this test when those lines were removed. The message tells the student to put them back. The comments do not protect the file.

## 6. New Python Feature pattern

Copy [new-python-feature.md](templates/new-python-feature.md) when a subject introduces a Python tool the student has not used. Include the purpose, a minimal example, the expected behavior, the prerequisites, common mistakes, and one official documentation link.

This prototype does not add that page to Variables. `locals()` stays inside the inspector. The exercise tells the student not to call it.

## 7. Proof of concept

The prototype is [Trace Age Next Year](../practices/01-python-basics/01-variables/exercises/02-trace-next-year/README.md).

- The exercise id, the printed integer, and the names `age` and `next_age` stay the same.
- The starter still raises `NotImplementedError`.
- The student edits between the two comments.
- The behavior test uses the new notes.
- The region test is the study aid.
- Two reflection questions are on the page. Pytest does not grade them.

## 8. Validation

From the repository root:

```bash
python -m pytest tests -q
python -m pytest practices/01-python-basics/01-variables/exercises/02-trace-next-year -q
python scripts/validate_repo.py
```

`pytest tests` must pass. The exercise command must fail on the unfinished starter and pass the region check. `validate_repo.py` must pass while the starter is unfinished.

GitHub integrity runs `python -m pytest tests -q` before the structure check. Grade submissions does not run on the teaching branch. This change does not make a starter pass.

## 9. Files

| File | Change |
| --- | --- |
| `tests/support.py` | Optional study notes, and the edit-region check |
| `tests/test_feedback.py` | Helper tests on stand-in programs |
| `tests/README.md` | How the notes work |
| `practices/01-python-basics/01-variables/exercises/02-trace-next-year/` | The prototype page, starter, and tests |
| `curriculum/templates/new-python-feature.md` | Pattern for a later new tool |
| `curriculum/templates/README.md` | Link to that pattern and to this note |
| `.github/workflows/validate.yml` | Run the helper tests |
| `README.md`, `PROGRESS.md`, `AGENTS.md` | Point to the prototype, and separate a passed test from mastery |
| `.cursor/rules/python-practice.mdc` | Keep the pattern on this one exercise |

## 10. Risks

- Only this exercise shows the longer failure. Other exercises still show the shorter message.
- A correct program fails the region test when the comments or the final `main()` call are gone. The fix is to put those lines back.
- The region check reads comments. It does not stop a student from editing the rest of the file.
- The time limit is unchanged. It is not a sandbox.
- A later merge into `student/answers` needs a new solution for this exercise. The copy on that branch already uses the old three-line output.
- Helper tests must keep passing after a student solves the exercise. They use stand-in programs, not this starter.

## 11. Next step

Phase 2, approved in the student-experience request, adds study notes to [Trace the Calls](../practices/03-functions/01-defining-functions/exercises/05-trace-the-calls/README.md) (`py.m03.def.t01`) and an instructor-only return demonstration. Do not copy the study notes onto another exercise until the instructor approves the next one.

The published Trace the Calls contract still stores `called`. The proposal to check only the printed lines is in [the demonstrations index](demonstrations/README.md). Do not apply it without approval.

Parameters and Return is published. The demonstration is still not a student exercise.

A later small batch can use the same notes on [Trace an Update](../practices/01-python-basics/01-variables/exercises/06-trace-an-update/README.md) (`py.m01.var.t01`). Stop there until the instructor asks for that batch.
