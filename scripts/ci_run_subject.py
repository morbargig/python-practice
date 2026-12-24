#!/usr/bin/env python3
"""Run one subject's exercise tests and write one NDJSON row per exercise.

Each exercise is graded from its pytest JUnit report. The progress report
keeps the same row fields and exercise ids.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

UNRESOLVED = "UNRESOLVED"
PASS = "PASS"
FAIL = "FAIL"
STUDENT_STATUSES = frozenset({UNRESOLVED, PASS, FAIL})

# Typed outcomes from the public checks.
_UNRESOLVED_TYPES = frozenset({"ExerciseNotFinished", "MissingExercise"})
# ProgramError is not in this set. expect_output reports NotImplementedError
# as ProgramError with the unfinished sentence below.
_INCORRECT_TYPES = frozenset(
    {
        "OutputMismatch",
        "ProgramTimeout",
        "StoredValueMismatch",
        "MissingName",
        "StoredTypeMismatch",
        "StepMismatch",
        "ProtectedTextMismatch",
        "ReturnedValueMismatch",
        "MissingFunction",
    }
)
# Exact course sentences. A different assertion that merely contains
# "not finished" is not an unfinished starter.
_UNFINISHED_SENTENCE = "The exercise is not finished. Write your program inside main()."
_UNFINISHED_FUNCTION_SENTENCE = (
    "The exercise is not finished. Write the function named in the exercise."
)
_EXPLANATION_SENTENCE = "The explanation is not written yet."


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


def _exception_name(message: str) -> str:
    head = message.split(":", 1)[0].strip()
    return head.rsplit(".", 1)[-1]


def _unresolved_failure(case: dict) -> bool:
    """True when this failed test is an untouched or missing starter."""
    message = str(case.get("message") or "")
    name = _exception_name(message)
    if name in _INCORRECT_TYPES:
        return False
    if name in _UNRESOLVED_TYPES:
        return True
    if name == "ProgramError" and _UNFINISHED_SENTENCE in message:
        return True
    if name == "ExerciseNotFinished" and _UNFINISHED_FUNCTION_SENTENCE in message:
        return True
    if name == "AssertionError" and _EXPLANATION_SENTENCE in message:
        return True
    return False


def classify(cases: list[dict] | None, returncode: int) -> str | None:
    """Return UNRESOLVED, PASS, or FAIL.

    Return None for an infrastructure error. None is not a student status.
    A skipped required test is an infrastructure error.
    """
    if not cases or any(case.get("outcome") == "error" for case in cases):
        return None
    if any(case.get("outcome") == "skipped" for case in cases):
        return None
    failures = [case for case in cases if case.get("outcome") == "failed"]
    if not failures:
        passed = returncode == 0 and all(case.get("outcome") == "passed" for case in cases)
        return PASS if passed else None
    if all(_unresolved_failure(case) for case in failures):
        return UNRESOLVED
    return FAIL


def count_results(cases: list[dict] | None) -> tuple[int, int]:
    """Return passed and failed counts from structured results.

    Collection errors count as failed. A missing report counts as neither.
    """
    if not cases:
        return 0, 0
    passed = sum(case.get("outcome") == "passed" for case in cases)
    failed = sum(case.get("outcome") in {"failed", "error"} for case in cases)
    return passed, failed


def parse_junit(path: Path) -> list[dict] | None:
    """Read pytest's JUnit report. Return None when it is missing or malformed."""
    if not path.is_file() or path.stat().st_size == 0:
        return None
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError:
        return None
    if root.tag not in {"testsuites", "testsuite"}:
        return None
    cases = [_case_result(case) for case in root.iter("testcase")]
    if cases:
        return cases
    for suite in root.iter("testsuite"):
        try:
            problems = int(suite.attrib.get("errors") or 0) + int(suite.attrib.get("failures") or 0)
        except ValueError:
            return None
        if problems:
            return [{"outcome": "error", "message": "Test results could not be read.", "name": ""}]
    return cases


def _node_message(node: ET.Element) -> str:
    """Use the structured message. Collection errors keep the last pytest line."""
    message = (node.attrib.get("message") or "").strip()
    if message and message != "collection failure":
        return message
    extra = ""
    for line in reversed((node.text or "").splitlines()):
        stripped = line.strip()
        if stripped.startswith("E "):
            extra = stripped[2:].strip()
            break
    if message and extra:
        return f"{message}: {extra}"
    return message or extra


def _case_result(case: ET.Element) -> dict:
    errors = list(case.findall("error"))
    failures = list(case.findall("failure"))
    if errors:
        outcome = "error"
        nodes = errors
    elif failures:
        outcome = "failed"
        nodes = failures
    elif case.find("skipped") is not None:
        outcome = "skipped"
        nodes = []
    else:
        outcome = "passed"
        nodes = []
    messages = [_node_message(node) for node in nodes]
    messages = [message for message in messages if message]
    return {
        "outcome": outcome,
        "message": "\n".join(messages),
        "name": case.attrib.get("name", ""),
    }


def detail_from_cases(cases: list[dict]) -> str:
    """Build the progress-report note from each failed test's own message."""
    parts = []
    seen = set()
    for case in cases:
        if case.get("outcome") not in {"failed", "error"}:
            continue
        message = _strip_exception_prefix(str(case.get("message") or ""))
        message = re.sub(r"\s+", " ", message).strip()
        if not message or message in seen:
            continue
        seen.add(message)
        parts.append(message)
    return " ".join(parts)[:400]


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


def collect_results(target: Path, cwd: Path | None = None) -> tuple[list[dict] | None, int, str]:
    """Run pytest and return structured cases, the exit code, and the terminal text."""
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "results.xml"
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                str(target),
                "-q",
                "--tb=line",
                f"--junitxml={report}",
            ],
            cwd=cwd or ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        captured = result.stdout + result.stderr
        return parse_junit(report), result.returncode, captured


def infrastructure_detail(cases: list[dict] | None, returncode: int) -> str:
    """Explain an infrastructure error without assigning a student status."""
    if not cases:
        return "Test results could not be read."
    if any(case.get("outcome") == "skipped" for case in cases):
        return "A required test was skipped."
    if any(case.get("outcome") == "error" for case in cases):
        return detail_from_cases(cases) or "Pytest could not collect the tests."
    if returncode != 0:
        return "The test run did not finish."
    return "The test run did not produce a student result."


def grade_exercise(folder: Path, cwd: Path | None = None) -> dict:
    """Grade one exercise folder from its JUnit cases."""
    cases, returncode, captured = collect_results(folder, cwd=cwd)
    status = classify(cases, returncode)
    if cases:
        passed, failed = count_results(cases)
    else:
        passed, failed = 0, 0
    if status is None:
        detail = infrastructure_detail(cases, returncode)
    else:
        detail = detail_from_cases(cases or []) or short_detail(captured)
    return {
        "status": status,
        "infrastructure_error": status is None,
        "tests_passed": passed,
        "tests_failed": failed,
        "detail": detail,
        "output": captured,
    }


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
    raw_subject = os.environ.get("CI_SUBJECT_PATH", "").strip()
    if not raw_subject:
        print("Infrastructure error: CI_SUBJECT_PATH is not set.", file=sys.stderr)
        return 2
    subject = Path(raw_subject).resolve()
    if not subject.is_dir():
        print(f"Infrastructure error: {subject} is not a directory.", file=sys.stderr)
        return 2
    output_path = Path(os.environ.get("CI_RESULT_NDJSON", "reports/subject.ndjson"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    module_number = os.environ.get("CI_MODULE_NUMBER", "")
    module_title = os.environ.get("CI_MODULE_TITLE", "")
    subject_title = os.environ.get("CI_SUBJECT_TITLE") or heading(subject, humanize(subject.name))
    rows = []
    failed = 0
    for folder in exercise_folders(subject):
        graded = grade_exercise(folder)
        status = graded["status"]
        if status != PASS:
            failed += 1
        number_match = re.match(r"^(\d+)", folder.name)
        rows.append(
            {
                "mode": "practice",
                "status": status,
                "infrastructure_error": graded["infrastructure_error"],
                "source": "ran",
                "module_number": module_number,
                "module_title": module_title,
                "subject_title": subject_title,
                "exercise_number": number_match.group(1) if number_match else "",
                "exercise_slug": folder.name,
                "exercise_title": heading(folder, humanize(folder.name)),
                "path": str(folder.relative_to(ROOT)),
                "tests_passed": graded["tests_passed"],
                "tests_failed": graded["tests_failed"],
                "detail": graded["detail"],
            }
        )
        label = status if status in STUDENT_STATUSES else "INFRASTRUCTURE"
        print(f"{label} {folder.name}", flush=True)
    output_path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
