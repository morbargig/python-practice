# Python Practice

Practice for students who are learning Python and algorithmic thinking. Each exercise is a short task, a starter file, and a test. The test checks what the program prints.

Lesson 01 is the only published lesson. Later lessons are listed in [ROADMAP.md](ROADMAP.md) and are not written yet.

## Contents

| | Where to go |
| --- | --- |
| [Start here](docs/getting-started.md) | Install and run one test |
| [Curriculum](CURRICULUM.md) | Lesson order and objectives |
| [Roadmap](ROADMAP.md) | What is published |
| [Progress](PROGRESS.md) | Checklist |
| [Glossary](curriculum/glossary.md) | English and Hebrew terms |
| [Lesson 01](lessons/lesson-01/README.md) | Variables, input, and output |
| [Exercises](practices/lesson-01/README.md) | Lesson 01 tasks, in study order |
| [Templates](curriculum/templates/README.md) | The pattern for a later lesson |
| [Notebook](labs/README.md) | Google Colab |

## Who it is for

Students who can open a folder and run a Python file. Lesson 01 uses variables, `input()`, `print()`, and arithmetic. It does not use loops or lists.

## How a practice works

1. Open [Lesson 01](lessons/lesson-01/README.md).
2. Read the study guide.
3. Open the next exercise, starting at [Print a Message](practices/lesson-01/01-print-a-message/README.md).
4. Write the program inside `main` in `exercise.py`.
5. Print the result. Do not return it.
6. Run the test for that exercise.
7. Check the edge cases named in the exercise.

For every task, use the same nine steps: read the problem, identify the input, identify the expected output, design the algorithm, trace the algorithm by hand, write the code, test the result, check the edge cases, and explain the solution.

## Install

macOS and Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Windows commands, Git, and GitHub steps are in [Getting started](docs/getting-started.md).

## Run the tests

One exercise:

```bash
pytest practices/lesson-01/01-print-a-message
```

All of Lesson 01:

```bash
pytest practices/lesson-01
```

A failing test means that exercise is not finished, or the printed lines do not match. The message shows the input, the expected lines, and the printed lines. The unfinished starter fails until you write the program. A passing test checks those printed lines. It does not prove speed, and it does not prove that every restriction was followed.

## GitHub Actions

`.github/workflows/validate.yml` checks the repository structure, the lesson metadata, the working examples, and the notebook demonstrations. It does not grade your exercises. A green check does not mean the exercises are solved. Run `pytest` on your computer for that.

## Repository structure

```text
curriculum/     Lesson metadata, study guide, glossary
docs/           Getting started
lessons/        Lesson map
practices/      Starter code and tests
labs/           Colab notebook
materials/      Links to the lesson sources
tests/          Shared test helper
exams/          Mock exams, not written yet
challenges/     Expert track, not written yet
```

`test.py` in a local copy may be an old scratch file. It is not a lesson, and it is not part of this repository.
