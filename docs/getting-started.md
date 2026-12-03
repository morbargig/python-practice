# Getting started

You need Python 3.11 or newer.

## Install

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Open Lesson 01

1. Read [the study guide](../curriculum/modules/py.l01-variables-io/study-guide.md).
2. Open [Print a Message](../practices/lesson-01/01-print-a-message/README.md).
3. Edit `exercise.py`. Write inside `main`.
4. Run the program:

```bash
python practices/lesson-01/01-print-a-message/exercise.py
```

5. Run the test:

```bash
pytest practices/lesson-01/01-print-a-message
```

The starter fails the test until the program prints the required line. That failure is expected.

## Input

Call `input()` with no message inside the parentheses. Each value is on its own line. Print only the result.

## Notebook

You can also open the lesson in Colab from [labs/README.md](../labs/README.md). The notebook explains the ideas. The graded exercises stay in `practices/`.

## What GitHub checks

The GitHub Action checks the course files and the demonstration notebook. It does not check your solutions. Use `pytest` locally to know if an exercise passes.
