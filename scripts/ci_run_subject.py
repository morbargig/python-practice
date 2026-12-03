#!/usr/bin/env python3
"""Run one subject's exercise tests and write one NDJSON row per exercise."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path


def heading(path: Path, fallback: str) -> str:
    readme = path / "README.md"
    if readme.is_file():
        for line in readme.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return fallback


def humanize(slug: str) -> str:
    name = re.sub(r"^\d+-", "", slug).replace("-", " ").strip()
    return name[:1].upper() + name[1:] if name else slug


def exercise_folders(subject: Path) -> list[Path]:
    exercises = subject / "exercises"
    if exercises.is_dir():
        return sorted(
            folder
            for folder in exercises.iterdir()
            if folder.is_dir() and (folder / "test_exercise.py").is_file()
        )
    if (subject / "test_exercise.py").is_file():
        return [subject]
    return []


def main() -> int:
    subject = Path(os.environ["CI_SUBJECT_PATH"]).resolve()
    output = Path(os.environ.get("CI_RESULT_NDJSON", "reports/subject.ndjson"))
    output.parent.mkdir(parents=True, exist_ok=True)
    module_number = os.environ.get("CI_MODULE_NUMBER", "")
    module_title = os.environ.get("CI_MODULE_TITLE", "")
    subject_title = os.environ.get("CI_SUBJECT_TITLE") or heading(subject, humanize(subject.name))
    rows = []
    failed = 0
    for folder in exercise_folders(subject):
        result = subprocess.run(
            [sys.executable, "-m", "pytest", str(folder), "-q", "--tb=line"],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True,
            text=True,
            check=False,
        )
        status = "pass" if result.returncode == 0 else "fail"
        if status == "fail":
            failed += 1
        number_match = re.match(r"^(\d+)", folder.name)
        rows.append(
            {
                "mode": "practice",
                "status": status,
                "source": "ran",
                "module_number": module_number,
                "module_title": module_title,
                "subject_title": subject_title,
                "exercise_number": number_match.group(1) if number_match else "",
                "exercise_slug": folder.name,
                "exercise_title": heading(folder, humanize(folder.name)),
                "path": str(folder.relative_to(Path(__file__).resolve().parents[1])),
            }
        )
        print(f"{status.upper():4} {folder.name}", flush=True)
    output.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
