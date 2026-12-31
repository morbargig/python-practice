# Getting started

You need Python 3.11 or newer, Git, and a GitHub account.

You can skip the Python install on your computer. Open the [dev container](../.devcontainer/README.md). It provides Python 3.12 and pytest inside Visual Studio Code or GitHub Codespaces. If you use it, skip sections 1, 7, and 8 below.

Docker and Codespaces are optional. The local install on this page is enough. The practice steps are in [Practice workflow](practice-workflow.md).

Use the official guides linked below. The commands are the short form for this course.

## 1. Install Python

Check the version after you install it.

```bash
python3 --version
```

On Windows, `python --version` may work after you turn on the PATH option.

### Windows

Download Python from [python.org/downloads](https://www.python.org/downloads/).

During setup, turn on **Add python.exe to PATH**.

The Windows guide is [Using Python on Windows](https://docs.python.org/3/using/windows.html).

### macOS

Download Python from [python.org/downloads](https://www.python.org/downloads/).

The macOS guide is [Using Python on a Mac](https://docs.python.org/3/using/mac.html).

### Linux

Install Python 3 and the venv package from your distribution. On Debian or Ubuntu:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

The Linux guide is [Using Python on Unix platforms](https://docs.python.org/3/using/unix.html).

## 2. Install Git

Download Git from [git-scm.com/downloads](https://git-scm.com/downloads).

Check it:

```bash
git --version
```

The Git book is [Pro Git](https://git-scm.com/book/en/v2).

## 3. Create a GitHub account

Open [github.com/signup](https://github.com/signup) and create a free account.

## 4. Fork the repository

A fork is your own copy on GitHub.

1. Open [github.com/morbargig/python-practice](https://github.com/morbargig/python-practice).
2. Click **Fork**.
3. Keep the fork under your account.

The GitHub guide is [Fork a repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo).

## 5. Clone the repository

Clone your fork, not the original repository. Replace `YOUR-NAME` with your GitHub name.

```bash
git clone https://github.com/YOUR-NAME/python-practice.git
cd python-practice
```

The GitHub guide is [Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository).

## 6. Open the folder

### VS Code or Cursor

1. Install [Visual Studio Code](https://code.visualstudio.com/) or Cursor.
2. Install the Python extension when the editor asks for it. Also install the Python Debugger extension if it is missing.
3. Choose **File**, then **Open Folder**, and open `python-practice`.
4. Choose the interpreter inside `.venv` after you create it in the next step. A debug run can also create `.venv` if it is missing.

The VS Code guide is [Getting Started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial).

### PyCharm

1. Install [PyCharm Community](https://www.jetbrains.com/pycharm/download/).
2. Choose **Open** and select the `python-practice` folder.
3. Set the interpreter to the `.venv` you create in the next step.

The PyCharm guide is [Quick start guide](https://www.jetbrains.com/help/pycharm/quick-start-guide.html).

## 7. Create a virtual environment

Run these commands from the repository folder. The official page is [venv](https://docs.python.org/3/library/venv.html).

### macOS and Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Windows Command Prompt

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

The start of the line shows `(.venv)` when the environment is active.

## 8. Install the dependencies

The only dependency is pytest. The official pip page is [Installing Python Modules](https://docs.python.org/3/installing/index.html).

```bash
python -m pip install -r requirements.txt
```

If `python` is not found, use `python3`.

## 9. Run a Python file

The unfinished exercise stops on purpose.

```bash
python practices/01-python-basics/03-input-and-output/exercises/01-print-a-message/exercise.py
```

You should see `NotImplementedError`. That means the starter is still empty. Write your program inside `main`. Then run the file again.

## 10. Run one test

In Visual Studio Code or Cursor:

1. Open `exercise.py` for that exercise.
2. Open **Run and Debug**.
3. Choose **Pytest: Closest Test**.
4. Click the green play button to start debug mode, or use **Run Without Debugging**.

The launch settings are in `.vscode/launch.json`. The first run creates `.venv` if it is missing. To stop on a line in debug mode, add a breakpoint, then start debug mode again. To step through `exercise.py`, choose **Python: Current File** and start debug mode.

You can also run these commands from the repository root after you activate `.venv`.

Windows PowerShell and Command Prompt:

```powershell
python -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

If your terminal uses `python3`:

```bash
python3 -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

The pytest guide is [How to invoke pytest](https://docs.pytest.org/en/stable/how-to/usage.html).

When an exercise has a quiz, open a file in that folder, choose **Quiz: Closest Quiz** in **Run and Debug**, and click the green play button. You can also start it from the repository root:

```bash
python scripts/run_quiz.py practices/01-python-basics/01-variables/exercises/07-explain-a-clear-name
```

Choose the answers in the window. The window shows the quiz title, the Python code when the quiz has code, and the choices. The answers save automatically. Then run the pytest command for that folder. Do not edit `answers.json` by hand. If a window cannot open, the same quiz command uses the terminal. The window uses Tkinter from the Python standard library. The official Python installers include it.

## 11. Run all Python Basics tests

Windows PowerShell and Command Prompt use the same `python -m pytest` command:

```powershell
python -m pytest practices/01-python-basics
```

Run this when you want to see every published Python Basics exercise. One exercise folder is enough while you are still working on that exercise.

The two Python Basics combined challenges are separate:

```powershell
python -m pytest challenges/27-combined-greeting-and-age challenges/28-combined-cost-and-change
```

Later challenges belong to later subjects. Do not run the whole `challenges` folder during Python Basics.

## 12. Read a test failure

Two failures are normal.

**The exercise is not finished.** `main` still raises `NotImplementedError`. Write the program.

**The printed output does not match.** The message shows three parts:

- Input: the lines the test sent
- Expected: the lines the test wants
- Got: the lines your program printed

Trace Age Next Year and Trace the Calls also name the check, give a hint, and name what to review. The other exercises keep this shorter message.

Check the capital letters, spaces, and the number of lines. `print` adds a line end. Do not add a second blank line.

A passed test checks the printed lines for the cases in that test file. That status is PASS. The practice steps are in [Practice workflow](practice-workflow.md).

## 13. Commit and push

Save your work in Git, then send it to your fork.

```bash
git status
git add practices/01-python-basics/03-input-and-output/exercises/01-print-a-message/exercise.py
git commit -m "Finish print a message"
git push
```

Add the files you changed. Do not commit `.venv`.

The Git book section is [Recording Changes to the Repository](https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository).

## 14. Update your fork

Do this when the instructor publishes a new subject.

1. Add the original repository once:

```bash
git remote add upstream https://github.com/morbargig/python-practice.git
```

2. Bring in the new commits:

```bash
git fetch upstream
git merge upstream/main
git push
```

If Git says the remote already exists, skip the first command.

The GitHub guide is [Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork).

## 15. Submit an assignment

1. Finish the exercises named in the Classroom post.
2. Run `python -m pytest` for those exercises.
3. Commit and push to your fork.
4. Paste the link to your fork in Google Classroom.

The Classroom text for Python Basics is [classroom.md](../practices/01-python-basics/classroom.md). An assignment that was already pasted does not change by itself.

## 16. Use Google Colab

Colab runs the notebook in the browser. It does not grade the exercises. The old Colab URL opens a pointer notebook. The working notebook is `practices/01-python-basics/notebook.ipynb`.

1. Open [labs/README.md](../labs/README.md).
2. Click **Open in Colab**.
3. Run the cells from top to bottom.

You can also upload the notebook at [colab.research.google.com](https://colab.research.google.com/).

The notebook explains the ideas. Write the graded programs in `exercise.py` on your computer.

## Where to go next

Read the [Python Basics study guide](../practices/01-python-basics/study-guide.md). Then open [Print a Message](../practices/01-python-basics/03-input-and-output/exercises/01-print-a-message/README.md).
