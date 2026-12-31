#!/usr/bin/env python3
"""Write the selected mock-exam questions.

Part A: exactly 3 of questions 1-4.
Part B: exactly 2 of questions 5-7.
Part C: exactly 2 of questions 8-10.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from exam_lib import EXAM_ROOT, load_exam, validate_selection  # noqa: E402


def parse_numbers(values):
    return [int(value) for value in values]


def main() -> int:
    parser = argparse.ArgumentParser(description="Select mock exam questions.")
    parser.add_argument("--part-a", nargs="+", required=True, help="Three questions from 1 2 3 4")
    parser.add_argument("--part-b", nargs="+", required=True, help="Two questions from 5 6 7")
    parser.add_argument("--part-c", nargs="+", required=True, help="Two questions from 8 9 10")
    args = parser.parse_args()
    exam = load_exam()
    selection = {
        "examId": exam["id"],
        "partA": parse_numbers(args.part_a),
        "partB": parse_numbers(args.part_b),
        "partC": parse_numbers(args.part_c),
    }
    errors = validate_selection(exam, selection)
    if errors:
        for error in errors:
            print(error)
        return 1
    path = EXAM_ROOT / "selection.json"
    path.write_text(json.dumps(selection, indent=2) + "\n", encoding="utf-8")
    print("Selected questions:")
    print(f"Part A: {selection['partA']}")
    print(f"Part B: {selection['partB']}")
    print(f"Part C: {selection['partC']}")
    print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
