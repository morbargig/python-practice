# Tests

Exercise tests live next to each starter, in `test_exercise.py`. The shared helper is [support.py](support.py). It runs `exercise.py` and captures the printed text. After the data-types lesson, a test can also read the names stored in `main`. After Parameters and Return, `expect_return` runs `exercise.py` in a separate process, calls the named function, and compares a returned value. A returned list of simple values can be compared too. The helper is [inspect_return.py](inspect_return.py). It writes a structured report. The parent process applies the time limit.

The inspector in [inspect_main.py](inspect_main.py) watches the function object stored as `main`. It reads that frame's local names. It does not call `locals()`. A nested function that is also named `main` is ignored. Students do not call `locals()`. They print the result.

A program that does not finish is stopped after a short time. The message says the program did not finish. It does not decide the cause. A crash shows the exception line. The full traceback stays available when `PY_PRACTICE_TRACEBACK=1`.

Student programs run in a separate process. That process does not receive course credentials or a GitHub token. A timeout is not a sandbox. An unfinished function is UNRESOLVED. A wrong returned value, a program exception, and a timeout are FAIL. A missing report or a broken check helper is an infrastructure error, not a student status.

These checks compare behavior. A restriction such as "do not use a list" stays with the instructor when the printed lines cannot show it.

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/01-add-two-numbers
python -m pytest practices/01-python-basics
```

Install pytest from [requirements.txt](../requirements.txt) first. Steps are in [the getting started guide](../docs/getting-started.md).

GitHub integrity runs the helper tests and confirms that unfinished starters still fail. A green integrity check does not grade your solution. Grade submissions runs on `student/answers`, or when an instructor starts it. An unfinished starter is UNRESOLVED. A wrong program is FAIL. A collection failure is an infrastructure error, not a student status.

A wrong print answer shows the input, the expected lines, and the printed lines. A wrong return answer shows the expected value and the returned value. A passing test checks the result named on the exercise page. It does not prove speed, and it does not prove that a forbidden tool was avoided.

## Study notes on one exercise

`expect_output` and `expect_program` accept three optional notes: `checked`, `hint`, and `review`. When a test passes them, a failure names the check, shows the expected result and the actual result, then shows the hint and the review line. The notes do not guess the cause.

Trace Age Next Year and Trace the Calls pass those notes. Parameters and Return tests also pass those notes. The other earlier exercises keep the shorter message.

`expect_student_region` checks the two edit comments and the `main()` call in Trace Age Next Year. The check is visual guidance plus a marker check. It is not a security boundary. It does not compare the other lines. A change outside the comments can still pass.

`expect_protected_unchanged` is an optional text comparison of the lines outside the region. Beginner exercises do not call it. It still is not a security boundary. Comments cannot stop an edit.

A failure can name one of these results: output mismatch, incorrect type, wrong stored value, missing variable, incorrect call sequence, a runtime exception, a timeout, or modified protected code. The message does not guess the cause.

## Editing boundaries

| Stage | Shape |
| --- | --- |
| Beginner | One `exercise.py`. The entry point calls `main()`. Trace Age Next Year marks the edit region. |
| Intermediate | A function with a named signature in `exercise.py`. Parameters and Return uses that shape. The test calls the function. |
| Advanced | More than one function when the subject asks for them. Trace the Calls asks for two functions above `main`. |

Run the helper tests from the repository root:

```bash
python -m pytest tests
```

The design notes are in [feedback-prototype.md](../curriculum/feedback-prototype.md).

Each exercise test file is named `test_exercise.py`. `pytest.ini` uses importlib mode so those tests can be collected together. The helper tests live in this folder. They are not exercise tests.

Quiz grading lives in [quiz.py](quiz.py). Students start a quiz with `python scripts/run_quiz.py PATH_TO_EXERCISE`, or with **Quiz: Closest Quiz** in **Run and Debug**. That runner saves `answers.json`. It does not grade the quiz. When a quiz has Python code, `quiz.json` names a local `context.py` or `context.txt` file. The runner shows that file. It does not run it. The runner tests in [test_quiz_runner.py](test_quiz_runner.py) do not open a window. The launch helper tests are in [test_closest_quiz.py](test_closest_quiz.py).
