# Student-readiness checklist

Use this checklist before you publish a new exercise, challenge, or mock-exam question, and before you change an existing one.

GitHub Actions can catch missing files, broken links, wrong function names, and exam point totals. It cannot prove that a student will understand the prose. A person must still read the page as a student.

Do not put a completed solution or an answer key in this repository.

## Task clarity

- [ ] The task says what to write and where to write it.
- [ ] The goal is one clear job.
- [ ] Print and return are not mixed.
- [ ] A value, an index, an element, and a position use the glossary words.

## Correct examples

- [ ] Every example input produces the example output.
- [ ] Spaces, capital letters, and line ends match the tests.
- [ ] A worked example uses the same rule as the task.

## Prerequisite accuracy

- [ ] The listed prerequisites are enough to solve the task.
- [ ] The task does not need a later subject.
- [ ] Python Basics does not need a loop or a list.
- [ ] A restriction from the original task is still present.

## Starter consistency

- [ ] The starter file name is `exercise.py`, or `answers.json` for a quiz.
- [ ] A quiz page tells the student to run `python scripts/run_quiz.py` on that folder. It does not tell the student to edit `answers.json` by hand.
- [ ] Function names and parameter names match the exercise page.
- [ ] The unfinished starter raises `NotImplementedError`, or the quiz choices are still `null`.
- [ ] The starter does not contain a solution.

## Test consistency

- [ ] Every behavior the tests check is written on the exercise page.
- [ ] The tests do not require an extra print, return, or name that the page does not ask for.
- [ ] A correct program can pass.
- [ ] A plausible wrong program fails.
- [ ] An unfinished coding starter stays UNRESOLVED.
- [ ] An unfinished quiz is not graded as correct.

## Appropriate difficulty

- [ ] The difficulty label is Beginner, Easy, Intermediate, Advanced, or Challenge.
- [ ] Expert is not used as a difficulty.
- [ ] A mock-exam question matches the difficulty of the other questions in the same part.

## English and Hebrew agreement

- [ ] If a Hebrew page exists, it asks for the same functions, inputs, outputs, and edge cases.
- [ ] Examples and numbers match.
- [ ] Neither page adds a restriction the other page omits.

## Correct execution commands

- [ ] The pytest command uses the real folder path.
- [ ] A quiz page shows the matching `python scripts/run_quiz.py` command.
- [ ] Beginner pages do not send the student to later challenges.
- [ ] Links resolve from the folder of the page that contains them.

## Correct edge cases

- [ ] Empty input, zero, one item, and equal values are named when they matter.
- [ ] Greater than is not written as greater than or equal to.
- [ ] Changing the original list is not written as creating a new list.

## Correct student feedback

- [ ] A failure shows what was checked, the expected result, and the actual result.
- [ ] The hint does not give the full algorithm.
- [ ] An unfinished coding starter is UNRESOLVED.
- [ ] An infrastructure error is not reported as a student FAIL.

## No solution leakage

- [ ] Public tests do not contain a full reference checker when that checker is the answer.
- [ ] Written trace numbers are not reused as public coding tests when the page says so.
- [ ] No `solutions/` folder and no instructor answer key were added.

## After the review

- [ ] `python scripts/validate_repo.py` passes.
- [ ] `python scripts/validate_student_readiness.py` passes.
- [ ] The unfinished starters still fail for the right reason.
- [ ] Temporary stand-in programs stayed outside the repository.
