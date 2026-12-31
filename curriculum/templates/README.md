# Subject templates

Copy a template when a new subject is approved. Replace the words in capitals. Do not start the next subject batch until the instructor approves it.

The student pages use simple English and the words in [the glossary](../glossary.md).

## README design

Use GitHub Flavored Markdown only. Keep the file name `README.md`.

- Put the title first, then one short subtitle.
- Put subject, activity, difficulty, and exam readiness in a table.
- Keep Python samples in fenced `python` blocks.
- Put hints in a collapsible `details` block. A hint must not reveal the assessed answer.
- Show quiz instructions only when the folder has `quiz.json`.
- A quiz page tells the student to run `python scripts/run_quiz.py` on that folder. The answers save automatically. Do not tell the student to edit `answers.json` by hand.
- End an exercise page with Previous and Next links.
- Do not add custom CSS, JavaScript, large banners, or external badge images.
- Keep relative links valid after a folder move.

## Nine steps

Every subject uses these steps:

1. Read the problem.
2. Identify the input.
3. Identify the expected output.
4. Design the algorithm.
5. Trace the algorithm by hand.
6. Write the code.
7. Test the result.
8. Check the edge cases.
9. Explain the solution.

## Files

| Template | Use |
| --- | --- |
| [lesson-readme.md](lesson-readme.md) | `practices/<module>/<subject>/README.md` |
| [study-guide.md](study-guide.md) | The student study guide |
| [specification.md](specification.md) | The instructor specification |
| [exercise-write-code.md](exercise-write-code.md) | Write a program |
| [exercise-predict-output.md](exercise-predict-output.md) | Predict printed lines |
| [exercise-trace-table.md](exercise-trace-table.md) | Complete a trace |
| [exercise-debug.md](exercise-debug.md) | Find and fix a bug |
| [exercise-complete-code.md](exercise-complete-code.md) | Fill missing lines |
| [exercise-explain.md](exercise-explain.md) | Explain in words |
| [exercise-combined.md](exercise-combined.md) | Join two earlier ideas |
| [homework.md](homework.md) | Homework that pytest does not grade |
| [assessment.md](assessment.md) | Instructor assessment, with no answer key |
| [classroom.md](classroom.md) | Google Classroom text |
| [presentation-outline.md](presentation-outline.md) | Gamma slides |
| [notebooklm-source.md](notebooklm-source.md) | Spoken source |
| [matrix-diagram.md](matrix-diagram.md) | Text diagram for a later matrix lesson |
| [new-python-feature.md](new-python-feature.md) | A Python tool the student has not used yet |

The feedback prototype is [feedback-prototype.md](../feedback-prototype.md). Study notes are on Trace Age Next Year and Trace the Calls. Parameters and Return also uses a hint and a review line. The instructor demonstration of `return` is [parameters and return](../demonstrations/parameters-and-return/README.md). It is not a published lesson. The published subject is [Parameters and Return](../../practices/03-functions/02-parameters-and-return/README.md).

## Difficulty and exam readiness

Use Beginner, Easy, Intermediate, Advanced, or Challenge.

Keep exam readiness separate. Use Practice or Lesson check. Do not write official exam until a syllabus exists.

## Activity target

A complete subject can use several activities. Python Basics used 10 coding exercises, 5 predictions, 3 traces, 3 debugging tasks, 3 completions, 2 explanations, and 2 combined challenges.

Use fewer when more tasks would repeat the same idea. Do not add a task only to reach a number.

## Tests

Public tests check printed output. After Parameters and Return, a test may also compare a returned value. A passing test does not prove speed, and it does not prove that every restriction was followed.

Python Basics programs print. They do not return a result. Starters raise `NotImplementedError`. Expert is a track, not a difficulty level.
