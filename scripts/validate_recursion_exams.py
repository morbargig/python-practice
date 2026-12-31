#!/usr/bin/env python3
"""Validate the three topic-specific recursion exams.

This checks structure and metadata. It does not grade student answers.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMS = (
    "recursion-exam-01",
    "recursion-exam-02",
    "recursion-exam-03",
)


def main() -> int:
    errors = 0
    for exam_id in EXAMS:
        script = ROOT / "exams" / exam_id / "scripts" / "validate_exam.py"
        if not script.is_file():
            print(f"ERROR: missing {script.relative_to(ROOT)}")
            errors += 1
            continue
        result = subprocess.run(
            [sys.executable, str(script)],
            cwd=ROOT,
            check=False,
        )
        if result.returncode != 0:
            errors += 1
    research = ROOT / "research" / "mahat-97103" / "exam-manifest.md"
    if not research.is_file():
        print("ERROR: missing research/mahat-97103/exam-manifest.md")
        errors += 1
    if errors:
        print(f"{errors} recursion-exam check(s) failed")
        return 1
    print("Recursion exam validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
