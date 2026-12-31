# Python Practice

Python programming practice and MAHAT exam preparation.

Practice for two paths: algorithmic exam preparation, and professional Python development. Each subject is a small unit. A teacher can teach one subject in a session, several subjects in one session, or one subject across sessions.

Python Basics, Control Flow, Defining Functions, Parameters and Return, Strings, Lists, and Recursion are published. Python Basics keeps the Lesson 01 activities. Control Flow adds comparisons, conditions, and loops. Defining Functions names a block of steps and calls it. Parameters and Return passes a value into a function and returns a value. Strings reads a character, walks the characters, and builds a new string. Lists stores elements, reads an element by index, and walks the list. Recursion writes a function that calls itself, then reads and traces recursive code. The other Functions subjects, the rest of Data Structures, modules 05 through 13, and the other Expert Algorithms subjects are planned and are not written yet.

## Contents

| | Where to go |
| --- | --- |
| [Start here](docs/getting-started.md) | Install and run one test |
| [Curriculum](CURRICULUM.md) | Modules, subjects, and rules |
| [Roadmap](ROADMAP.md) | What is published |
| [Paths](paths/README.md) | Exam, professional, and expert order |
| [Progress](PROGRESS.md) | Checklist |
| [Glossary](curriculum/glossary.md) | English and Hebrew terms |
| [Python Basics](practices/01-python-basics/README.md) | The first published subjects |
| [Control Flow](practices/02-control-flow/README.md) | Comparisons, conditions, and loops |
| [Functions](practices/03-functions/README.md) | Defining Functions, Parameters and Return, and Recursion are published. The next subjects stay planned. |
| [Data Structures](practices/04-data-structures/README.md) | Strings and Lists are published. Tuples, dictionaries, and sets stay planned. |
| [Expert Algorithms](practices/14-expert-algorithms/README.md) | Stacks, queues, backtracking, dynamic programming, and graphs stay planned. |
| [Practices](practices/README.md) | All 14 modules |
| [Challenges](challenges/README.md) | Combined tasks |
| [Mock exams](exams/README.md) | Unofficial practice papers and recursion topic exams |
| [Templates](curriculum/templates/README.md) | The pattern for a later subject |
| [Notebook](labs/README.md) | Google Colab |
| [Dev container](.devcontainer/README.md) | Python 3.12 inside VS Code or Codespaces |

## Who it is for

Students who can open a folder and run a Python file. Python Basics uses variables, `input()`, `print()`, and arithmetic. It does not use loops or lists. Control Flow adds comparisons, conditions, and loops. It still does not use lists. Defining Functions names a block of steps and calls it. The function prints. It does not return a value, and it does not take a value in the call. Parameters and Return passes a value into a function and returns a value. Strings reads one character, walks the characters, and builds a new string. Strings programs print. Lists stores elements in order. A Lists function can return a value. Print and return stay different.

## How a practice works

1. Open [Python Basics](practices/01-python-basics/README.md).
2. Read the subject page.
3. Open the next exercise, starting at [Print a Message](practices/01-python-basics/03-input-and-output/exercises/01-print-a-message/README.md).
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

Visual Studio Code and GitHub Codespaces can open the [dev container](.devcontainer/README.md). It provides Python 3.12 and pytest. You do not install Python on your computer.

## Run the tests

Visual Studio Code and Cursor can run the test from the debug buttons. The launch settings are in [`.vscode/launch.json`](.vscode/launch.json).

1. Open the repository folder.
2. Open `exercise.py` for the exercise you are working on.
3. Open **Run and Debug**.
4. Choose **Pytest: Closest Test**.
5. Click the green play button to start debug mode. To run the test without stopping on breakpoints, use **Run Without Debugging**.

The first run creates `.venv` if it is missing, and installs pytest. The result appears in the terminal. An unfinished starter fails until you write the program.

To stop on a line, click to the left of the line number. That mark is a breakpoint. Start debug mode again. Use the debug buttons to continue or to step to the next line. To step through `exercise.py` itself, open that file, choose **Python: Current File**, and start debug mode.

Other launch choices:

| Choice | What it runs |
| --- | --- |
| **Pytest: Closest Test** | The test file for the open exercise, challenge, or exam question |
| **Pytest: Current Folder** | Every test in the open file's folder |
| **Pytest: Choose File or Folder** | A path you type, such as `practices/01-python-basics` |
| **Quiz: Closest Quiz** | The quiz in the open exercise or exam question folder |
| **Quiz: Choose Folder** | A quiz folder you type, such as `exams/recursion-exam-01/questions/q01` |
| **Python: Current File** | The open Python file, such as `exercise.py` |

You can also run these commands from the repository root after you activate `.venv`. On Windows PowerShell and Command Prompt, use `python -m pytest`.

One exercise:

```bash
python -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

All published Python Basics tests:

```bash
python -m pytest practices/01-python-basics challenges/27-combined-greeting-and-age challenges/28-combined-cost-and-change
```

Control Flow, after Python Basics:

```bash
python -m pytest practices/02-control-flow
```

Defining Functions, after Control Flow:

```bash
python -m pytest practices/03-functions/01-defining-functions challenges/35-call-the-right-message
```

Parameters and Return, after Defining Functions:

```bash
python -m pytest practices/03-functions/02-parameters-and-return
```

Strings, after For Loops and Type Conversion:

```bash
python -m pytest practices/04-data-structures/strings
```

Lists, after For Loops, Basic Counters and Accumulators, and Parameters and Return:

```bash
python -m pytest practices/04-data-structures/lists
```

Recursion, after Parameters and Return, For Loops, While Loops, and Lists:

```bash
python -m pytest practices/03-functions/03-recursion
```

A failing test means that exercise is not finished, or the checked result does not match. A print check shows the input, the expected lines, and the printed lines. A return check shows the expected value and the returned value. The unfinished starter fails until you write the program. A passing test checks the result named on the exercise page. It does not prove speed, and it does not prove that every restriction was followed.

[Trace Age Next Year](practices/01-python-basics/01-variables/exercises/02-trace-next-year/README.md) and [Trace the Calls](practices/03-functions/01-defining-functions/exercises/05-trace-the-calls/README.md) also name the check, show a short hint, and name what to review. The other exercises keep the shorter message.

The practice steps are in [Practice workflow](docs/practice-workflow.md). A passing test means PASS. An unfinished starter is UNRESOLVED. A submitted program that fails a required test is FAIL.

## GitHub Actions

Three workflows have different jobs.

**Repository integrity** is [validate.yml](.github/workflows/validate.yml). It runs on this branch and on pull requests. It checks syntax, metadata, exercise ids, structure, links, the test helpers, the notebook demonstrations, the unfinished starters, the mock-exam structure, and the student-readiness checks. An unfinished starter is valid. A green check does not grade your solution. A green check also does not prove that a page is easy to understand. New exercise changes use the [student-readiness checklist](docs/student-readiness-checklist.md).

**Grade submissions** is [exercise-tests.yml](.github/workflows/exercise-tests.yml). It runs on the `student/answers` branch, on a pull request into that branch, or when an instructor starts the workflow on a selected branch. It does not run on the teaching branch. A starter fails there until the program is written. A wrong printed line fails. Each subject is one check. Open the **Progress report** artifact for the total, passed, failed, and unresolved exercises, and the completion percentage.

**Grade mock exam** is [exam-grade.yml](.github/workflows/exam-grade.yml). It runs on the `student/answers` branch, on a pull request into that branch, or when an instructor starts the workflow. It does not run on the teaching branch. It grades only the selected mock-exam questions of each exam that has a complete selection. It does not require every practice exercise to pass.

Run the same grade on a submission checkout:

```bash
python scripts/run_practice_ci.py
```

The report is written to `reports/progress-report.md`. On the teaching branch this command fails because the starters are unfinished. That failure is expected there.

The simplest submission path is `student/answers`, or a pull request into that branch. GitHub Classroom is not required.

## Old Lesson 01 paths

The old Lesson 01 pages still open, and they point here. An old exercise folder URL is not kept as a folder. The map is on the [old practice page](practices/lesson-01/README.md).

The old Functions folder names and the old Recursion folder are not kept. The new paths are on [the Recursion path page](curriculum/recursion-id-map.md).

A student fork does not update itself. A Google Classroom assignment that already quotes an old path does not update itself. The old Colab URL opens a pointer notebook. The working notebook is `practices/01-python-basics/notebook.ipynb`.

## Repository structure

```text
practices/      Subjects and their exercises
paths/          Exam, professional, and expert order
curriculum/     Metadata, glossary, templates
docs/           Getting started and the practice workflow
.devcontainer/  Python environment for VS Code and Codespaces
challenges/     Combined tasks
exams/          Mock exams and recursion topic exams. Mock Exam 01, Mock Exam 02, and Mock Exam 03 are unofficial practice.
labs/           Old Colab entry
tests/          Shared test helper
```

`test.py` in a local copy may be an old scratch file. It is not a subject, and it is not part of this repository.
