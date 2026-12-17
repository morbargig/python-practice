# Tests

Exercise tests live next to each starter, in `test_exercise.py`. The shared helper is [support.py](support.py). It runs `exercise.py` and captures the printed text. After the data-types lesson, a test can also read the names stored in `main`. That list is what `locals()` returns. A program that does not finish is stopped after a short time.

From the repository root:

```bash
python -m pytest practices/01-python-basics/05-arithmetic/exercises/01-add-two-numbers
python -m pytest practices/01-python-basics
```

Install pytest from [requirements.txt](../requirements.txt) first. Steps are in [the getting started guide](../docs/getting-started.md).

GitHub validation runs these tests only to confirm that unfinished starters still fail. A green GitHub check does not mean your solution is graded. Unfinished starters fail here, and that is expected until you write the program.

A wrong answer shows the input, the expected lines, and the printed lines. A passing test checks those lines. It does not prove speed, and it does not prove that a forbidden tool was avoided.

## Study notes on one exercise

`expect_output` and `expect_program` accept three optional notes: `checked`, `hint`, and `review`. When a test passes them, a failure names the check, shows the expected result and the actual result, then shows the hint and the review line. The notes do not guess the cause.

Trace Age Next Year is the only exercise that passes those notes. The other exercises keep the shorter message. `expect_student_region` checks the two edit comments in that exercise. The check is a study aid. It is not a security boundary.

Run the helper tests from the repository root:

```bash
python -m pytest tests
```

The design notes are in [feedback-prototype.md](../curriculum/feedback-prototype.md).

Every test file is named `test_exercise.py`. `pytest.ini` uses importlib mode so the tests can be collected together.
