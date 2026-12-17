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


def classify(output: str, returncode: int) -> str:
    """Map one pytest run to a student status. Do not call a pass mastery."""
    if returncode == 0:
        return "pass"
    lowered = output.lower()
    if (
        "not finished" in lowered
        or "not written yet" in lowered
        or "explanation is not written" in lowered
    ):
        return "not_started"
    return "fail"


def count_tests(output: str) -> tuple[int, int]:
    summary = ""
    for line in output.splitlines():
        if re.search(r"\b(?:passed|failed|error)", line) and " in " in line:
            summary = line.strip()
    passed = failed = 0
    passed_match = re.search(r"(\d+) passed", summary)
    failed_match = re.search(r"(\d+) failed", summary)
    error_match = re.search(r"(\d+) error", summary)
    if passed_match:
        passed = int(passed_match.group(1))
    if failed_match:
        failed = int(failed_match.group(1))
    if error_match:
        failed += int(error_match.group(1))
    return passed, failed


def _strip_exception_prefix(text: str) -> str:
    """Drop a leading exception class so the note starts with the student message."""
    match = re.match(r"((?:[\w]+\.)*)([A-Za-z_]\w*): ", text)
    if not match:
        return text
    module, name = match.group(1), match.group(2)
    if module or name.endswith("Error") or name.endswith("Exception"):
        return text[match.end():]
    return text


def short_detail(output: str) -> str:
    kept = []
    for line in output.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith(("=", "FAILED ", "/")):
            continue
        if re.match(r"^\d+ (?:failed|passed|error)", stripped):
            break
        if stripped.startswith("E "):
            kept.append(stripped[2:].strip())
            continue
        if kept:
            kept.append(stripped)
    text = _strip_exception_prefix(re.sub(r"\s+", " ", " ".join(kept)).strip())
    return text[:400]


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
    output_path = Path(os.environ.get("CI_RESULT_NDJSON", "reports/subject.ndjson"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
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
        captured = result.stdout + result.stderr
        status = classify(captured, result.returncode)
        tests_passed, tests_failed = count_tests(captured)
        if status != "pass":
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
                "tests_passed": tests_passed,
                "tests_failed": tests_failed,
                "detail": short_detail(captured),
            }
        )
        print(f"{status.upper():4} {folder.name}", flush=True)
    output_path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
