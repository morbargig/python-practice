# Student-readiness audit

This report records a review of every published practice exercise, challenge, and mock-exam question.
Planned subjects were excluded because they have no published exercises.
Temporary stand-in programs stayed outside the repository. No instructor solution was added.

GitHub Actions cannot prove that prose is understandable. Each row below was read against the README, starter, tests, and prerequisites.

## Coverage

This review uses four coverage labels.

- Fully inspected: the README, starter, tests, and prerequisites were read.
- Functionally tested: a correct temporary program passed, and a plausible wrong program failed. Temporary programs stayed outside the repository.
- Documentation-only: the page was read, and pytest only checks that a written placeholder is gone.
- Unverified: the item was not reviewed.

Counts:

- Total published exercises, challenges, and exam questions: 206
- Fully inspected: 206
- Functionally tested coding or mixed coding questions: 193
- Functionally tested quiz: Mock Exam 01 Question 3. Every choice 1 to 4 was tried for each part.
- Documentation-only written tasks: 13 explain exercises and 3 written-only exam questions. Mixed exam questions with a written part were also traced by running the given functions.
- Unverified published items: 0
- README files fixed: 108
- Test files fixed: 12
- Metadata files fixed: 1
- Unresolved P0 issues: 0
- Unresolved P1 issues: 0
- Remaining P2 notes: see Remaining risks

Stand-in results:

- Unfinished coding starters: UNRESOLVED
- Unfinished explain and written-exam placeholders: FAIL, because those checks ask the student to replace the placeholder
- Unfinished Mock Exam 01 Question 3 choices: UNRESOLVED
- Correct coding stand-ins: PASS for all 193 coding or mixed coding questions
- Incorrect coding stand-ins: FAIL
- Correct Question 3 choices: PASS
- Incorrect Question 3 choices: FAIL
- Incorrect stand-ins cannot grade written explanations

Mock Exam 01 Question 3 is now an automated quiz. The earlier written-trace review of that question is no longer the current page.

## Inventory

| Path | Topic | README | Tests | Prerequisites | Difficulty | Result | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `practices/01-python-basics/01-variables/exercises/01-age-next-year` | Variables | Fixed | OK | py.l01.e03 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/01-variables/exercises/02-trace-next-year` | Variables | OK | OK | py.l01.e04 | Beginner | Ready | None |
| `practices/01-python-basics/01-variables/exercises/03-predict-a-new-value` | Variables | Fixed | OK | The Variables page. | Beginner | Ready | Prerequisite now names the Variables page. |
| `practices/01-python-basics/01-variables/exercises/04-update-a-stored-number` | Variables | OK | OK | py.l01.e04 | Easy | Ready | None |
| `practices/01-python-basics/01-variables/exercises/05-keep-two-values` | Variables | OK | OK | py.m01.var.e01 | Easy | Ready | None |
| `practices/01-python-basics/01-variables/exercises/06-trace-an-update` | Variables | Fixed | OK | py.m01.var.e01 | Easy | Ready | Restrictions now match the printed score after the update. |
| `practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name` | Variables | Fixed | OK | py.m01.var.e02 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/01-python-basics/02-data-types/exercises/01-print-four-types` | Data Types | Fixed | Fixed | The Data Types page. | Beginner | Ready | Page and test now require the stored names and types. |
| `practices/01-python-basics/02-data-types/exercises/02-predict-value-and-text` | Data Types | OK | OK | py.m01.dt.e01 | Beginner | Ready | None |
| `practices/01-python-basics/02-data-types/exercises/03-trace-four-names` | Data Types | OK | OK | py.m01.dt.e01 | Easy | Ready | None |
| `practices/01-python-basics/02-data-types/exercises/04-fix-a-quoted-number` | Data Types | Fixed | Fixed | py.m01.dt.p01 | Easy | Ready | Test now checks that count is the integer 3. |
| `practices/01-python-basics/03-input-and-output/exercises/01-print-a-message` | Input and Output | Fixed | OK | None. Start here. | Beginner | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/03-input-and-output/exercises/02-read-and-print-a-name` | Input and Output | Fixed | OK | py.l01.e01 | Beginner | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/03-input-and-output/exercises/03-predict-two-lines` | Input and Output | Fixed | OK | py.l01.e01 | Beginner | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/03-input-and-output/exercises/04-print-two-values` | Input and Output | OK | OK | py.l01.e01 | Beginner | Ready | None |
| `practices/01-python-basics/03-input-and-output/exercises/05-predict-a-space` | Input and Output | OK | OK | py.m01.io.e01 | Easy | Ready | None |
| `practices/01-python-basics/03-input-and-output/exercises/06-read-two-lines` | Input and Output | OK | OK | py.l01.e02 | Easy | Ready | None |
| `practices/01-python-basics/03-input-and-output/exercises/07-fix-an-input-prompt` | Input and Output | Fixed | OK | py.l01.e02 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/01-python-basics/04-type-conversion/exercises/01-predict-text-and-number` | Type Conversion | Fixed | OK | py.l01.e03 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/04-type-conversion/exercises/02-debug-joined-text` | Type Conversion | Fixed | OK | py.l01.e03 | Easy | Ready | Starter id now matches the exercise id. |
| `practices/01-python-basics/04-type-conversion/exercises/03-explain-text-and-number` | Type Conversion | Fixed | OK | py.l01.p02 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/04-type-conversion/exercises/04-read-a-decimal` | Type Conversion | OK | OK | py.l01.d01 | Easy | Ready | None |
| `practices/01-python-basics/04-type-conversion/exercises/05-predict-str-and-int` | Type Conversion | OK | OK | py.m01.tc.e01 | Easy | Ready | None |
| `practices/01-python-basics/04-type-conversion/exercises/06-fix-a-decimal` | Type Conversion | OK | OK | py.m01.tc.e01 | Intermediate | Ready | None |
| `practices/01-python-basics/04-type-conversion/exercises/07-complete-text-from-a-number` | Type Conversion | OK | OK | py.l01.w01 | Easy | Ready | None |
| `practices/01-python-basics/05-arithmetic/exercises/01-add-two-numbers` | Arithmetic Operators | Fixed | OK | py.l01.e02 | Easy | Ready | Starter id now matches the exercise id. |
| `practices/01-python-basics/05-arithmetic/exercises/02-rectangle-area` | Arithmetic Operators | Fixed | OK | py.l01.e03 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/05-arithmetic/exercises/03-minutes-to-seconds` | Arithmetic Operators | Fixed | OK | py.l01.e05 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/05-arithmetic/exercises/04-shopping-bill` | Arithmetic Operators | Fixed | OK | py.l01.e05 and py.l01.c02 | Intermediate | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/05-arithmetic/exercises/05-calculate-an-average` | Arithmetic Operators | Fixed | OK | py.l01.e03 and the study guide section on the average. | Intermediate | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/05-arithmetic/exercises/06-debug-item-cost` | Arithmetic Operators | Fixed | OK | py.l01.c02 | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/05-arithmetic/exercises/07-complete-difference` | Arithmetic Operators | Fixed | OK | py.l01.e03 | Easy | Ready | Input now says exercise.py already reads the lines. |
| `practices/01-python-basics/05-arithmetic/exercises/08-complete-one-item` | Arithmetic Operators | Fixed | OK | py.l01.e05 | Easy | Ready | Input now says exercise.py already reads the lines. |
| `practices/01-python-basics/05-arithmetic/exercises/09-predict-precedence` | Arithmetic Operators | OK | OK | py.l01.e03 | Easy | Ready | None |
| `practices/01-python-basics/05-arithmetic/exercises/10-add-then-multiply` | Arithmetic Operators | OK | OK | py.m01.ar.p01 | Intermediate | Ready | None |
| `practices/01-python-basics/05-arithmetic/exercises/11-trace-a-two-step-cost` | Arithmetic Operators | Fixed | OK | py.l01.e05 | Easy | Ready | Restrictions now print only cost. |
| `practices/01-python-basics/06-integer-division/exercises/01-seconds-to-hours` | Integer Division and Remainder | Fixed | OK | py.l01.e06 and py.l01.c03 | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/02-change-in-coins` | Integer Division and Remainder | Fixed | OK | py.l01.e07 and py.l01.t03 | Challenge | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/03-predict-three-divisions` | Integer Division and Remainder | Fixed | OK | The study guide section on arithmetic. | Easy | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/04-predict-125-seconds` | Integer Division and Remainder | Fixed | OK | The study guide diagram for hours, minutes, and seconds. | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/05-predict-change` | Integer Division and Remainder | Fixed | OK | The study guide diagram for coins. | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/06-trace-5000-seconds` | Integer Division and Remainder | Fixed | OK | The study guide diagram. Do this before py.l01.e07. | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/07-trace-change` | Integer Division and Remainder | Fixed | OK | The study guide coin diagram. Do this before py.l01.e10. | Challenge | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/08-debug-hours` | Integer Division and Remainder | Fixed | OK | py.l01.e07 | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/09-complete-groups` | Integer Division and Remainder | Fixed | OK | py.l01.p03. Do this before py.l01.e07. | Intermediate | Ready | Input now says exercise.py already reads the lines. |
| `practices/01-python-basics/06-integer-division/exercises/10-explain-largest-coin` | Integer Division and Remainder | Fixed | OK | The study guide coin diagram. | Advanced | Ready | Study-guide link now points to study-guide.md. |
| `practices/01-python-basics/06-integer-division/exercises/11-print-the-last-digit` | Integer Division and Remainder | OK | Fixed | py.l01.c03 | Easy | Ready | Public tests were aligned with the exercise page. |
| `practices/01-python-basics/06-integer-division/exercises/12-predict-two-digits` | Integer Division and Remainder | OK | OK | py.m01.id.e01 | Easy | Ready | None |
| `practices/01-python-basics/06-integer-division/exercises/13-split-tens-and-ones` | Integer Division and Remainder | OK | OK | py.m01.id.e01 | Intermediate | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/01-predict-comparison-results` | Comparisons | Fixed | OK | py.m01.arithmetic | Beginner | Ready | Example output now matches the shown program. |
| `practices/02-control-flow/01-comparisons/exercises/02-check-zero` | Comparisons | OK | OK | py.m02.cmp.p01 | Beginner | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/03-compare-two-numbers` | Comparisons | OK | OK | py.m02.cmp.e04 | Easy | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/04-check-equal-values` | Comparisons | OK | OK | py.m02.cmp.e01 | Easy | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/05-check-a-positive-number` | Comparisons | OK | OK | py.m02.cmp.e02 | Easy | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/06-trace-a-comparison` | Comparisons | Fixed | OK | py.m02.cmp.e03 | Easy | Ready | Example and restriction now match the two printed lines. |
| `practices/02-control-flow/01-comparisons/exercises/07-complete-a-comparison` | Comparisons | Fixed | OK | py.m02.cmp.t01 | Easy | Ready | Input now says exercise.py already reads the lines. |
| `practices/02-control-flow/01-comparisons/exercises/08-fix-a-comparison` | Comparisons | OK | OK | py.m02.cmp.c01 | Easy | Ready | None |
| `practices/02-control-flow/01-comparisons/exercises/09-explain-greater-than` | Comparisons | Fixed | OK | py.m02.cmp.d01 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/02-conditions/exercises/01-predict-one-branch` | Conditions | Fixed | OK | py.m02.cmp.w01 | Beginner | Ready | Example output now matches score 59. |
| `practices/02-control-flow/02-conditions/exercises/02-positive-negative-or-zero` | Conditions | OK | OK | py.m02.cond.p01 | Easy | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/03-even-or-odd` | Conditions | OK | OK | py.m02.cond.e01 | Easy | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/04-complete-the-else` | Conditions | Fixed | OK | py.m02.cond.e02 | Easy | Ready | Starter now includes the if branch. Input says the line is already read. |
| `practices/02-control-flow/02-conditions/exercises/05-largest-of-two` | Conditions | OK | OK | py.m02.cond.c01 | Easy | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/06-smallest-of-two` | Conditions | OK | Fixed | py.m02.cond.e03 | Easy | Ready | Public tests were aligned with the exercise page. |
| `practices/02-control-flow/02-conditions/exercises/07-trace-a-boundary` | Conditions | Fixed | OK | py.m02.cond.e04 | Easy | Ready | Example now shows Pass for score 60. |
| `practices/02-control-flow/02-conditions/exercises/08-number-inside-a-range` | Conditions | OK | OK | py.m02.cond.t01 | Easy | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/09-largest-of-three` | Conditions | OK | OK | py.m02.cond.e05 | Intermediate | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/10-grade-classification` | Conditions | OK | OK | py.m02.cond.e06 | Intermediate | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/11-divisible-by-both` | Conditions | OK | OK | py.m02.cond.e07 | Intermediate | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/12-fix-overlapping-conditions` | Conditions | OK | Fixed | py.m02.cond.e08 | Intermediate | Ready | Public tests were aligned with the exercise page. |
| `practices/02-control-flow/02-conditions/exercises/13-triangle-check` | Conditions | OK | OK | py.m02.cond.d01 | Intermediate | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/14-explain-one-label` | Conditions | Fixed | OK | py.m02.cond.e09 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/02-conditions/exercises/15-leap-year` | Conditions | OK | OK | py.m02.cond.w01 | Advanced | Ready | None |
| `practices/02-control-flow/02-conditions/exercises/16-shopping-discount` | Conditions | OK | OK | py.m02.cond.e10 | Advanced | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/01-predict-a-range` | For Loops | Fixed | OK | py.m02.cond.e11 | Beginner | Ready | Example output now matches range(5, 0, -2). |
| `practices/02-control-flow/03-for-loops/exercises/02-print-1-to-n` | For Loops | OK | OK | py.m02.for.p01 | Easy | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/03-print-n-to-1` | For Loops | OK | OK | py.m02.for.e01 | Easy | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/04-trace-a-loop` | For Loops | Fixed | OK | py.m02.for.e02 | Easy | Ready | Example now shows the range(1, 4) trace. |
| `practices/02-control-flow/03-for-loops/exercises/05-complete-a-range` | For Loops | Fixed | OK | py.m02.for.t01 | Easy | Ready | Input now says exercise.py already reads the line. |
| `practices/02-control-flow/03-for-loops/exercises/06-fix-the-stop-value` | For Loops | OK | OK | py.m02.for.c01 | Easy | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/07-print-even-numbers` | For Loops | OK | OK | py.m02.for.d01 | Easy | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/08-print-odd-numbers` | For Loops | OK | OK | py.m02.for.e03 | Easy | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/09-print-multiples` | For Loops | OK | OK | py.m02.for.e04 | Intermediate | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/10-multiplication-table` | For Loops | OK | OK | py.m02.for.e05 | Intermediate | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/11-numbers-divisible-by-k` | For Loops | OK | OK | py.m02.for.e06 | Intermediate | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/12-loop-and-condition` | For Loops | OK | OK | py.m02.for.e07 | Intermediate | Ready | None |
| `practices/02-control-flow/03-for-loops/exercises/13-explain-stop-and-step` | For Loops | Fixed | OK | py.m02.for.e08 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/04-while-loops/exercises/01-predict-a-while-loop` | While Loops | Fixed | OK | py.m02.for.w01 | Easy | Ready | Example output now matches the start value 3. |
| `practices/02-control-flow/04-while-loops/exercises/02-count-up` | While Loops | OK | OK | py.m02.while.p01 | Easy | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/03-countdown` | While Loops | OK | OK | py.m02.while.e01 | Easy | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/04-trace-the-counter` | While Loops | Fixed | OK | py.m02.while.e02 | Easy | Ready | Example now shows 1, 2, 3. |
| `practices/02-control-flow/04-while-loops/exercises/05-complete-the-condition` | While Loops | Fixed | OK | py.m02.while.t01 | Easy | Ready | Input now says exercise.py already reads the line. |
| `practices/02-control-flow/04-while-loops/exercises/06-multiples-until-a-limit` | While Loops | OK | OK | py.m02.while.c01 | Easy | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/07-fix-an-infinite-loop` | While Loops | OK | OK | py.m02.while.e03 | Intermediate | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/08-read-until-zero` | While Loops | OK | OK | py.m02.while.d01 | Intermediate | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/09-read-until-valid` | While Loops | OK | OK | py.m02.while.e04 | Intermediate | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/10-repeat-until-target` | While Loops | OK | OK | py.m02.while.e05 | Intermediate | Ready | None |
| `practices/02-control-flow/04-while-loops/exercises/11-convert-a-counted-loop` | While Loops | Fixed | OK | py.m02.while.e06 | Advanced | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/04-while-loops/exercises/12-compare-for-and-while` | While Loops | Fixed | OK | py.m02.while.e07 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/05-nested-loops/exercises/01-predict-nested-output` | Nested Loops | Fixed | OK | py.m02.while.w01 | Easy | Ready | Example output now matches the 2 by 2 walk. |
| `practices/02-control-flow/05-nested-loops/exercises/02-rectangle-of-stars` | Nested Loops | OK | OK | py.m02.nest.p01 | Easy | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/03-square-of-numbers` | Nested Loops | OK | OK | py.m02.nest.e01 | Easy | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/04-trace-outer-and-inner` | Nested Loops | Fixed | OK | py.m02.nest.e02 | Easy | Ready | Example now shows the four pairs. |
| `practices/02-control-flow/05-nested-loops/exercises/05-complete-the-inner-loop` | Nested Loops | Fixed | Fixed | py.m02.nest.t01 | Easy | Ready | Zero columns now print no lines. Input says the lines are already read. |
| `practices/02-control-flow/05-nested-loops/exercises/06-increasing-triangle` | Nested Loops | OK | OK | py.m02.nest.c01 | Intermediate | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/07-decreasing-triangle` | Nested Loops | OK | OK | py.m02.nest.e03 | Intermediate | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/08-multiplication-grid` | Nested Loops | OK | OK | py.m02.nest.e04 | Intermediate | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/09-all-number-pairs` | Nested Loops | OK | OK | py.m02.nest.e05 | Intermediate | Ready | None |
| `practices/02-control-flow/05-nested-loops/exercises/10-print-coordinates` | Nested Loops | OK | Fixed | py.m02.nest.e06 | Intermediate | Ready | Public tests were aligned with the exercise page. |
| `practices/02-control-flow/05-nested-loops/exercises/11-explain-outer-and-inner` | Nested Loops | Fixed | OK | py.m02.nest.e07 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/06-basic-counters/exercises/01-predict-a-running-total` | Basic Counters and Accumulators | Fixed | OK | py.m02.nest.w01 | Easy | Ready | Example output now matches the printed total 6. |
| `practices/02-control-flow/06-basic-counters/exercises/02-print-with-a-counter` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.p01 | Easy | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/03-trace-a-sum` | Basic Counters and Accumulators | Fixed | OK | py.m02.cnt.e01 | Easy | Ready | Example now shows 6. |
| `practices/02-control-flow/06-basic-counters/exercises/04-complete-the-start-value` | Basic Counters and Accumulators | Fixed | OK | py.m02.cnt.t01 | Easy | Ready | Starter no longer uses None. The page shows the incomplete code. |
| `practices/02-control-flow/06-basic-counters/exercises/05-sum-from-1-to-n` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.c01 | Easy | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/06-count-even-numbers` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e02 | Easy | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/07-count-divisible-values` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e03 | Intermediate | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/08-sum-of-even-numbers` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e04 | Intermediate | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/09-factorial` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e05 | Intermediate | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/10-count-positive-inputs` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e06 | Intermediate | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/11-count-negative-inputs` | Basic Counters and Accumulators | Fixed | OK | py.m02.cnt.e07 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/02-control-flow/06-basic-counters/exercises/12-average-of-n-values` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e08 | Intermediate | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/13-trace-a-maximum` | Basic Counters and Accumulators | Fixed | OK | py.m02.cnt.e09 | Intermediate | Ready | Example now shows -1. |
| `practices/02-control-flow/06-basic-counters/exercises/14-fix-the-maximum-start` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.t02 | Advanced | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/15-largest-of-n-values` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.d01 | Advanced | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/16-smallest-of-n-values` | Basic Counters and Accumulators | OK | Fixed | py.m02.cnt.e10 | Advanced | Ready | Added a test where the smallest value is not first. |
| `practices/02-control-flow/06-basic-counters/exercises/17-statistics-until-zero` | Basic Counters and Accumulators | OK | OK | py.m02.cnt.e11 | Advanced | Ready | None |
| `practices/02-control-flow/06-basic-counters/exercises/18-explain-the-maximum-start` | Basic Counters and Accumulators | Fixed | OK | py.m02.cnt.e12 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/03-functions/01-defining-functions/exercises/01-predict-two-calls` | Defining Functions | Fixed | OK | py.m02.nested-loops | Beginner | Ready | Example 1 now shows both calls. |
| `practices/03-functions/01-defining-functions/exercises/02-print-a-welcome` | Defining Functions | OK | OK | py.m03.def.p01 | Beginner | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/03-call-a-function-twice` | Defining Functions | OK | OK | py.m03.def.e01 | Easy | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/04-two-functions-in-order` | Defining Functions | OK | OK | py.m03.def.e02 | Easy | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/05-trace-the-calls` | Defining Functions | Fixed | OK | py.m03.def.e03 | Easy | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/03-functions/01-defining-functions/exercises/06-add-the-call` | Defining Functions | OK | OK | py.m03.def.t01 | Easy | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/07-fix-the-indented-line` | Defining Functions | OK | OK | py.m03.def.c01 | Intermediate | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/08-read-inside-the-function` | Defining Functions | OK | OK | py.m03.def.d01 | Intermediate | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/09-one-function-calls-another` | Defining Functions | OK | OK | py.m03.def.e04 | Intermediate | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/10-repeat-a-block` | Defining Functions | OK | OK | py.m03.def.e05 | Advanced | Ready | None |
| `practices/03-functions/01-defining-functions/exercises/11-explain-define-and-call` | Defining Functions | Fixed | OK | py.m03.def.e06 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `practices/03-functions/02-parameters-and-return/exercises/01-predict-print-and-return` | Parameters and Return | OK | OK | py.m03.defining | Beginner | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/02-return-a-doubled-number` | Parameters and Return | OK | OK | py.m03.param.p01 | Beginner | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/03-add-two-values` | Parameters and Return | OK | OK | py.m03.param.e01 | Easy | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/04-trace-a-returned-sum` | Parameters and Return | OK | OK | py.m03.param.e02 | Easy | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/05-complete-the-return` | Parameters and Return | OK | OK | py.m03.param.t01 | Easy | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/06-fix-print-instead-of-return` | Parameters and Return | OK | OK | py.m03.param.c01 | Intermediate | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/07-return-a-sign-label` | Parameters and Return | OK | OK | py.m03.param.d01 | Intermediate | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/08-one-function-uses-another` | Parameters and Return | OK | OK | py.m03.param.e03 | Intermediate | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/09-read-call-and-print` | Parameters and Return | OK | OK | py.m03.param.e04 | Advanced | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/10-explain-print-and-return` | Parameters and Return | OK | OK | py.m03.param.e05 | Intermediate | Ready | None |
| `practices/03-functions/02-parameters-and-return/exercises/11-bill-with-a-function` | Parameters and Return | OK | OK | py.m03.param.e05, py.m03.param.w01 | Challenge | Ready | None |
| `practices/04-data-structures/strings/exercises/01-predict-a-character-and-an-index` | Strings | OK | OK | py.m02.for.e01, py.m01.tc.e01 | Beginner | Ready | None |
| `practices/04-data-structures/strings/exercises/02-print-the-first-character` | Strings | OK | OK | py.m04.str.p01 | Beginner | Ready | None |
| `practices/04-data-structures/strings/exercises/03-print-the-length` | Strings | OK | OK | py.m04.str.e01 | Easy | Ready | None |
| `practices/04-data-structures/strings/exercises/04-trace-a-walk` | Strings | OK | OK | py.m04.str.e02 | Easy | Ready | None |
| `practices/04-data-structures/strings/exercises/05-complete-the-last-index` | Strings | Fixed | OK | py.m04.str.t01 | Easy | Ready | Input now says exercise.py already reads the line. |
| `practices/04-data-structures/strings/exercises/06-fix-the-last-character` | Strings | OK | OK | py.m04.str.c01 | Intermediate | Ready | None |
| `practices/04-data-structures/strings/exercises/07-print-each-character` | Strings | OK | OK | py.m04.str.d01 | Easy | Ready | None |
| `practices/04-data-structures/strings/exercises/08-count-a-letter` | Strings | Fixed | OK | py.m04.str.e03, py.m02.cnt.e01 | Intermediate | Ready | Prerequisite now includes a counter exercise. |
| `practices/04-data-structures/strings/exercises/09-build-without-spaces` | Strings | OK | OK | py.m04.str.e04 | Advanced | Ready | None |
| `practices/04-data-structures/strings/exercises/10-explain-index-and-character` | Strings | OK | OK | py.m04.str.e03 | Intermediate | Ready | None |
| `practices/04-data-structures/strings/exercises/11-reverse-a-word` | Strings | OK | OK | py.m04.str.e05 | Advanced | Ready | None |
| `practices/04-data-structures/strings/exercises/12-word-report` | Strings | OK | OK | py.m04.str.e06, py.m04.str.w01 | Challenge | Ready | None |
| `practices/04-data-structures/lists/exercises/01-predict-an-element-and-an-index` | Lists | OK | OK | py.m02.for.e01, py.m02.cnt.e01, py.m03.param.e01 | Beginner | Ready | None |
| `practices/04-data-structures/lists/exercises/02-print-the-first-element` | Lists | OK | OK | py.m04.list.p01 | Beginner | Ready | None |
| `practices/04-data-structures/lists/exercises/03-print-the-length` | Lists | OK | OK | py.m04.list.e01 | Easy | Ready | None |
| `practices/04-data-structures/lists/exercises/04-trace-a-walk` | Lists | OK | OK | py.m04.list.e02 | Easy | Ready | None |
| `practices/04-data-structures/lists/exercises/05-complete-the-last-index` | Lists | Fixed | OK | py.m04.list.t01 | Easy | Ready | Input now says exercise.py already reads the lines. |
| `practices/04-data-structures/lists/exercises/06-fix-the-last-element` | Lists | OK | OK | py.m04.list.c01 | Intermediate | Ready | None |
| `practices/04-data-structures/lists/exercises/07-print-each-element` | Lists | OK | OK | py.m04.list.d01 | Easy | Ready | None |
| `practices/04-data-structures/lists/exercises/08-count-a-target` | Lists | OK | OK | py.m04.list.e03 | Intermediate | Ready | None |
| `practices/04-data-structures/lists/exercises/09-replace-an-element` | Lists | OK | OK | py.m04.list.e03 | Intermediate | Ready | None |
| `practices/04-data-structures/lists/exercises/10-add-and-remove-the-last` | Lists | OK | OK | py.m04.list.e05 | Intermediate | Ready | None |
| `practices/04-data-structures/lists/exercises/11-explain-value-and-index` | Lists | OK | OK | py.m04.list.e03 | Intermediate | Ready | None |
| `practices/04-data-structures/lists/exercises/12-keep-even-values` | Lists | Fixed | Fixed | py.m04.list.e04, py.m04.list.e06, py.m03.param.e05 | Advanced | Ready | Prerequisite now includes Parameters and Return. Test checks the original list. |
| `practices/04-data-structures/lists/exercises/13-return-a-count` | Lists | OK | OK | py.m04.list.e04, py.m03.param.e05 | Advanced | Ready | None |
| `practices/04-data-structures/lists/exercises/14-sum-of-even-values` | Lists | OK | OK | py.m04.list.e04 | Advanced | Ready | None |
| `practices/04-data-structures/lists/exercises/15-list-report` | Lists | OK | OK | py.m04.list.e07, py.m04.list.e08, py.m04.list.e09, py.m04.list.w01 | Challenge | Ready | None |
| `challenges/27-combined-greeting-and-age` | Challenge | OK | OK | py.l01.e02 and py.l01.e04 | Intermediate | Ready | None |
| `challenges/28-combined-cost-and-change` | Challenge | OK | OK | py.l01.e08 and py.l01.e10 | Challenge | Ready | None |
| `challenges/29-number-statistics` | Challenge | OK | OK | py.m02.cnt.w01 | Advanced | Ready | None |
| `challenges/30-positive-and-negative-numbers` | Challenge | Fixed | OK | py.m02.m01 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `challenges/31-divisibility-statistics` | Challenge | Fixed | OK | py.m02.m02 | Intermediate | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `challenges/32-increasing-input` | Challenge | Fixed | OK | py.m02.m03 | Advanced | Ready | Exercise page wording, examples, or steps were aligned with the tests. |
| `challenges/33-number-pattern` | Challenge | OK | OK | py.m02.m04 | Intermediate | Ready | None |
| `challenges/34-combined-loop-challenge` | Challenge | OK | OK | py.m02.m05 | Challenge | Ready | None |
| `challenges/35-call-the-right-message` | Challenge | OK | OK | py.m03.def.w01 | Challenge | Ready | None |
| `exams/mock-exam-01/questions/q01` | Python Mock Exam 01 / Stable shelf labels | Fixed | OK | strings, functions, loops, input | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q02` | Python Mock Exam 01 / Even numbers and adjacent pairs | Fixed | OK | remainder, lists, loops, functions | Exam practice | Ready | Part labels now match the rest of the paper. Question already used even numbers and adjacent pairs. |
| `exams/mock-exam-01/questions/q03` | Python Mock Exam 01 / Trace a valley check | Fixed | Fixed | lists, loops, trace | Exam practice | Ready | Question 3 is now an automated quiz in `quiz_answers.py`. Every choice was checked. |
| `exams/mock-exam-01/questions/q04` | Python Mock Exam 01 / Workshop seats | Fixed | OK | classes, lists, functions | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q05` | Python Mock Exam 01 / Heat jumps in a weather log | Fixed | Fixed | lists, functions, comparisons | Exam practice | Ready | Part c now asks for a log and a limit. Out-of-range k is documented and tested. |
| `exams/mock-exam-01/questions/q06` | Python Mock Exam 01 / Bike rental stations | Fixed | OK | classes, constructors, lists | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q07` | Python Mock Exam 01 / Trace a reverse window score | Fixed | OK | strings, lists, trace | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q08` | Python Mock Exam 01 / Layered matrices | Fixed | OK | matrices, nested loops, complexity | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q09` | Python Mock Exam 01 / Museum exhibits | Fixed | OK | classes, lists, methods | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-01/questions/q10` | Python Mock Exam 01 / Falling numbers by recursion | Fixed | OK | recursion, integer division, lists | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q01` | Python Mock Exam 02 / Ready garden tags | Fixed | OK | strings, functions, loops, input | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q02` | Python Mock Exam 02 / Positive numbers and rising pairs | Fixed | Fixed | comparisons, lists, loops, functions | Exam practice | Ready | Replaced digit-span with positive numbers and rising pairs. |
| `exams/mock-exam-02/questions/q03` | Python Mock Exam 02 / Trace a wave check | Fixed | OK | lists, loops, trace | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q04` | Python Mock Exam 02 / Clinic visit minutes | Fixed | Fixed | classes, lists, functions | Exam practice | Ready | Added an empty-list print test. |
| `exams/mock-exam-02/questions/q05` | Python Mock Exam 02 / Score recoveries in a match log | Fixed | OK | lists, functions, comparisons | Exam practice | Ready | Part c now asks for a log and a floor. |
| `exams/mock-exam-02/questions/q06` | Python Mock Exam 02 / Language course lessons | Fixed | OK | classes, constructors, lists | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q07` | Python Mock Exam 02 / Trace a shifted match score | Fixed | OK | strings, lists, trace | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q08` | Python Mock Exam 02 / Framed matrices | Fixed | OK | matrices, nested loops, complexity | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q09` | Python Mock Exam 02 / Ferry cabins | Fixed | OK | classes, lists, methods | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |
| `exams/mock-exam-02/questions/q10` | Python Mock Exam 02 / Step numbers by recursion | Fixed | OK | recursion, integer division, lists | Exam practice | Ready | Hebrew page now includes the missing English sections or the nine steps. |

## Issues found and fixed

### P0 — `practices/01-python-basics/01-variables/exercises/06-trace-an-update/README.md`

- Problem: Restrictions told the student to print both values of score. The test expects only the score after the update.
- Evidence: README Restrictions: Print both values of `score`. Test printed `15`.
- Severity: P0
- Fix applied: Restrictions now say to store both values and print only the score after the update.
- Verification: The page, study guide, and test now ask for the same printed line.

### P0 — `practices/01-python-basics/05-arithmetic/exercises/11-trace-a-two-step-cost/README.md`

- Problem: Restrictions told the student to print each stored value. The test expects only cost.
- Evidence: README: Print each value when it is stored. Test printed `24`.
- Severity: P0
- Fix applied: Restrictions now name price, count, and cost, and print only cost.
- Verification: The page and test now ask for one printed product.

### P1 — `practices/02-control-flow/02-conditions/exercises/04-complete-the-else/`

- Problem: The unfinished starter printed `Negative` for a negative input, then stopped with `NotImplementedError`.
- Evidence: The starter kept the `if` branch and raised after it. The negative test expects only `Negative`.
- Severity: P1
- Fix applied: The starter now reads the number and raises `NotImplementedError`. The page tells the student to write both branches.
- Verification: The unfinished starter no longer prints a result.

### P1 — `docs/getting-started.md`

- Problem: The beginner command ran the whole challenges folder.
- Evidence: Old command: `python -m pytest practices/01-python-basics challenges`.
- Severity: P1
- Fix applied: Beginners now run `python -m pytest practices/01-python-basics`. Challenges 27 and 28 have a separate command.
- Verification: The getting-started page and validator now require the narrower command.

### P1 — `practices/01-python-basics/*/exercises/*/README.md`

- Problem: Some pages labeled a link as study-guide.md while pointing at a subject README.
- Evidence: Link text `study-guide.md` with a relative subject README target.
- Severity: P1
- Fix applied: Those links now point to `practices/01-python-basics/study-guide.md`.
- Verification: The student-readiness validator checks that a study-guide.md label points at that file name.

### P1 — `practices/01-python-basics/04-type-conversion/exercises/02-debug-joined-text/exercise.py`

- Problem: Starter ids were swapped with Add Two Numbers.
- Evidence: Debug starter named `py.l01.e03`. Add Two Numbers starter named `py.l01.d01`.
- Severity: P1
- Fix applied: Each starter now names its own id.
- Verification: The validator now fails when a starter id does not match metadata.

### P1 — `practices/02-control-flow predict and trace pages`

- Problem: Examples showed a shorter program or a different case than the tests.
- Evidence: Example outputs did not match the public expected lines.
- Severity: P1
- Fix applied: Examples now show the graded output. A second example is labeled as not this exercise.
- Verification: Correct stand-ins print the example lines, and those lines match the tests.

### P1 — `practices/03-functions/01-defining-functions/exercises/01-predict-two-calls/README.md`

- Problem: Example 1 showed one call. The shown program calls `show_bell` twice.
- Evidence: Example: Ding / Dong. Test: Ding / Dong / Ding / Dong.
- Severity: P1
- Fix applied: Example 1 now shows four lines.
- Verification: A private run of the shown program printed those four lines.

### P1 — `complete-code pages whose starter already reads input`

- Problem: The Input section still told the student to call `input()`. A second read fails the tests.
- Evidence: Starter already contains `input()`. README Input said to call `input()`.
- Severity: P1
- Fix applied: Those Input sections now say `exercise.py` already reads the lines.
- Verification: The starter files were left unchanged. The pages now match the starters.

### P1 — `practices/02-control-flow/06-basic-counters/exercises/16-smallest-of-n-values/test_exercise.py`

- Problem: Every public case had the smallest value first. A program that printed the first integer passed.
- Evidence: Incorrect stand-in printed the first input and passed 4 tests.
- Severity: P1
- Fix applied: Added `3 / 5 / -2 / 1`, which prints `-2`.
- Verification: The same incorrect stand-in now fails `test_later_smallest`. A correct stand-in still passes.

### P1 — `exams/mock-exam-02/questions/q02/`

- Problem: The digit-span question was harder than the simplified Exam 01 Question 2.
- Evidence: Old required names: `digit_span` and `count_same_span`.
- Severity: P1
- Fix applied: The question is now Positive numbers and rising pairs: `count_positive` and `count_rising_pairs`. Scoring stays 12 points.
- Verification: English, Hebrew, starter, tests, and exam.json use the new names. Exam 01 Question 2 was not restored to digit-edge-sum.

### P1 — `exams/mock-exam-01/questions/q05/README.md and exams/mock-exam-02/questions/q05/README.md`

- Problem: Part c asked for a log of length 4 and omitted the second argument.
- Evidence: Old text asked only for a log.
- Severity: P1
- Fix applied: The pages now ask for a log and a `limit` or `floor`.
- Verification: Hebrew pages were updated with the same request.

### P1 — `Hebrew exam question pages`

- Problem: Some Hebrew pages omitted Input, Output, Restrictions, Edge cases, or Steps.
- Evidence: Section headings present in English were missing in Hebrew.
- Severity: P1
- Fix applied: The missing sections were added in Hebrew.
- Verification: Each exam question now has a Hebrew page with the same required names.

### P2 — `explain exercise Test sections`

- Problem: The Test section described a printed-output failure. Pytest only checks the placeholder.
- Evidence: Old sentence: A test failure shows the input, the expected output, and the output your program printed.
- Severity: P2
- Fix applied: Explain pages now say pytest only checks that the placeholder is gone.
- Verification: The tests still do not grade the words.

### P2 — `practices/04-data-structures/lists/exercises/12-keep-even-values/`

- Problem: The first returning Lists function omitted a Parameters prerequisite. The test did not check mutation.
- Evidence: Prerequisites listed only earlier Lists ids.
- Severity: P2
- Fix applied: Added `py.m03.param.e05`. The test now checks that the original list stays the same.
- Verification: A stand-in that returns a new list of even values passes. A stand-in that changes the original list fails.

## Written traces checked by hand

- Exam 01 Question 3: `is_valley([9, 6, 3, 4, 8, 8])` returns `False`.
- Exam 02 Question 3: `is_wave([4, 7, 3, 8, 2, 6])` returns `True`. The claim that the first value is always smaller than the last is false.
- Exam 01 Question 7: `window_score("lamp", "metal")` returns `2`. `chain_ok(["lamp", "metal", "late", "time"])` returns `False`.
- Exam 02 Question 7: `shift_score("stone", "tone")` returns `4`. `relay_ok(["stone", "tone", "ones", "nest"])` returns `True`.
- Exam 01 Question 10: `is_falling(9521)` is `True`. `is_falling(9551)` is `False`. `first_falling([12, 41, 21, 9])` is `41`.
- Exam 02 Question 10: `is_step(2321)` is `True`. `is_step(2324)` is `False`. `first_step([14, 45, 23, 8])` is `45`.

## Remaining risks

- Public tests usually check printed lines or returned values. A restriction such as "do not use a list" stays with the instructor when the printed lines cannot show it.
- List Report asks for the true average. For integer lists, the count of values greater than `sum / N` is the same as the count of values greater than `sum // N`. The public tests cannot separate those two averages.
- Some loop tests check `N = 0` and do not also send a negative `N`.
- Exam framework helper tests still use dummy names such as `digit_span` and `edge_sum`. Those names are not student questions.
- An unfinished explanation currently reports FAIL, not UNRESOLVED. Pytest still does not grade the words.
- Mock Exam 01 Question 3 public tests store the expected choices. The question page says those choices are not hidden.
- After the merge with `main`, Mock Exam 01 Question 3 is the automated quiz from the later exam change.
- Recursion and "no loop" rules on the last exam questions stay with instructor review.
- A return check compares the returned value. Extra printed text from a return function is not always a public failure.
- This review read every published page. It cannot prove that every future student will find every sentence easy.

## Validation commands

These commands were run after the fixes:

- `python -m pytest tests -q` — 55 passed
- `python -m pytest exams/mock-exam-01/tests -q` — 24 passed
- `python -m pytest exams/mock-exam-02/tests -q` — 24 passed
- `python exams/mock-exam-01/scripts/validate_exam.py` — passed
- `python exams/mock-exam-02/scripts/validate_exam.py` — passed
- `python scripts/validate_repo.py` — passed
- `python scripts/run_notebook_demos.py` — passed
- `python scripts/check_unfinished_starters.py` — unfinished starters fail as expected
- `python scripts/validate_student_readiness.py` — passed for 186 published practice exercises and challenges, plus both mock exams

The 186 count is the practice and challenge inventory. The 20 mock-exam questions were reviewed separately, for 206 published items in total.

## Known issues A to D

- Issue A: beginner command fixed in `docs/getting-started.md`.
- Issue B: study-guide labels now match `study-guide.md` destinations.
- Issue C: Mock Exam 01 Question 2 remains even numbers and adjacent even pairs, including empty lists, zero, negatives, and overlapping pairs.
- Issue D: Mock Exam 02 Question 2 was simplified to a new list-count question of the same shape as Exam 01 Question 2.

