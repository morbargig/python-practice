#!/usr/bin/env python3
"""Grade every mock exam that has a complete question selection.

Each exam keeps its own report files. An exam with an empty selection is
skipped. If no exam is selected, the command fails.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def exam_dirs():
    exams = ROOT / "exams"
    if not exams.is_dir():
        return []
    found = []
    for path in sorted(exams.iterdir()):
        if path.is_dir() and (path / "exam.json").is_file() and (path / "scripts" / "grade_exam.py").is_file():
            found.append(path)
    return found


def selection_is_complete(exam_dir: Path) -> bool:
    selection_path = exam_dir / "selection.json"
    exam_path = exam_dir / "exam.json"
    if not selection_path.is_file() or not exam_path.is_file():
        return False
    selection = json.loads(selection_path.read_text(encoding="utf-8"))
    exam = json.loads(exam_path.read_text(encoding="utf-8"))
    rules = exam.get("selection") or {}
    for key in ("partA", "partB", "partC"):
        values = selection.get(key) or []
        choose = (rules.get(key) or {}).get("choose")
        if choose is None or len(values) != choose:
            return False
    return True


def main() -> int:
    requested = None
    if len(sys.argv) > 1:
        requested = sys.argv[1]
    graded = 0
    worst = 0
    for exam_dir in exam_dirs():
        exam_id = exam_dir.name
        if requested and exam_id != requested:
            continue
        if not selection_is_complete(exam_dir):
            print(f"Skip {exam_id}: selection is not complete.")
            continue
        print(f"Grade {exam_id}")
        result = subprocess.run(
            [sys.executable, str(exam_dir / "scripts" / "grade_exam.py")],
            cwd=ROOT,
            check=False,
        )
        graded += 1
        if result.returncode > worst:
            worst = result.returncode
    if graded == 0:
        print("No mock exam has a complete selection.")
        return 1
    return worst


if __name__ == "__main__":
    raise SystemExit(main())
