#!/usr/bin/env python3
"""Open one exercise quiz and save the student choices.

Usage, from the repository root:

    python scripts/run_quiz.py PATH_TO_EXERCISE
    python3 scripts/run_quiz.py PATH_TO_EXERCISE

The window needs Tkinter. If Tkinter or a display is missing, the same
quiz runs in the terminal. Students do not edit answers.json by hand.
This script does not grade the quiz.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
for path in (ROOT, SCRIPTS):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from quiz_session import QuizSessionError, open_exercise  # noqa: E402
from quiz_terminal import run_terminal  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Open a quiz and save answers.json automatically."
    )
    parser.add_argument(
        "exercise",
        help="Exercise folder that contains quiz.json",
    )
    parser.add_argument(
        "--terminal",
        action="store_true",
        help="Answer in the terminal, even when a window can open",
    )
    return parser


def choose_mode(force_terminal: bool) -> str:
    if force_terminal:
        return "terminal"
    try:
        from quiz_gui import gui_available
    except ImportError:
        return "terminal"
    if gui_available():
        return "gui"
    return "terminal"


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        session = open_exercise(args.exercise)
    except QuizSessionError as error:
        print(error, file=sys.stderr)
        return 1
    mode = choose_mode(args.terminal)
    if mode == "gui":
        try:
            from quiz_gui import GuiUnavailable, run_gui
        except ImportError as error:
            print(f"The quiz window could not open: {error}", file=sys.stderr)
            print("Continuing in the terminal.", file=sys.stderr)
            return run_terminal(session)
        try:
            return run_gui(session)
        except GuiUnavailable as error:
            print(f"The quiz window could not open: {error}", file=sys.stderr)
            print("Continuing in the terminal.", file=sys.stderr)
            return run_terminal(session)
    if not args.terminal:
        print("A quiz window is not available. Using the terminal.")
    return run_terminal(session)


if __name__ == "__main__":
    sys.exit(main())
