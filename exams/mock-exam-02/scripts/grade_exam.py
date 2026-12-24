#!/usr/bin/env python3
"""Grade the selected mock-exam questions and write Markdown and JSON reports.

Only selected questions contribute to the unofficial practice-exam score.
Unselected questions are not failed or unresolved submissions.
A final grade is omitted while instructor review is pending.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[2]
sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from ci_run_subject import classify, collect_results, count_results  # noqa: E402
from exam_lib import (  # noqa: E402
    EXAM_ROOT,
    FAIL,
    PASS,
    UNRESOLVED,
    load_exam,
    load_json,
    question_map,
    score_question,
    selected_numbers,
    validate_selection,
)


def test_outcomes_from_cases(cases):
    outcomes = {}
    for case in cases or []:
        name = case.get("name") or ""
        outcomes[name] = case.get("outcome")
    return outcomes


def grade_selected(exam_root: Path, selection: dict, manual_grades: dict) -> dict:
    exam = load_exam(exam_root)
    errors = validate_selection(exam, selection)
    if errors:
        return {
            "examId": exam["id"],
            "infrastructureError": True,
            "errors": errors,
            "finalGrade": None,
            "complete": False,
        }
    questions = question_map(exam)
    selected = selected_numbers(selection)
    rows = []
    infrastructure = False
    details = []
    for number in selected:
        question = questions[number]
        folder = exam_root / question["path"]
        cases, returncode, captured = collect_results(folder, cwd=REPO_ROOT)
        status = classify(cases, returncode)
        passed, failed = count_results(cases)
        if status is None:
            infrastructure = True
            details.append(f"Question {number}: test infrastructure failed.")
        scored = score_question(question, status, test_outcomes_from_cases(cases), manual_grades)
        scored["testsPassed"] = passed
        scored["testsFailed"] = failed
        scored["infrastructureError"] = status is None
        if status is None:
            scored["status"] = None
            scored["automatedAwarded"] = 0
            scored["provisionalAutomated"] = 0
        rows.append(scored)
        if captured and status == FAIL:
            details.append(f"Question {number} failed one or more public tests.")
    automated = sum(row["automatedAwarded"] for row in rows)
    manual_pending = any(row["manualPending"] for row in rows)
    manual = None if manual_pending else sum(row["manualAwarded"] or 0 for row in rows)
    awarded_known = automated + (0 if manual is None else manual)
    complete = (not infrastructure) and (not manual_pending) and all(
        row["status"] in {PASS, FAIL, UNRESOLVED} for row in rows
    )
    final_grade = awarded_known if complete else None
    if final_grade is not None and final_grade > 100:
        final_grade = 100
    completion = None
    if not infrastructure and rows:
        passed_count = sum(1 for row in rows if row["status"] == PASS)
        completion = round((passed_count / len(rows)) * 100, 2)
    return {
        "examId": exam["id"],
        "official": False,
        "selected": {
            "partA": selection.get("partA"),
            "partB": selection.get("partB"),
            "partC": selection.get("partC"),
        },
        "questions": rows,
        "automatedPoints": automated,
        "manualPoints": manual,
        "manualReviewPending": manual_pending,
        "provisionalPoints": awarded_known,
        "finalGrade": final_grade,
        "complete": complete,
        "completionPercent": completion,
        "infrastructureError": infrastructure,
        "errors": details,
        "maxPoints": 100,
    }


def render_markdown(report: dict) -> str:
    lines = [
        "# Mock Exam 02 report",
        "",
        f"Exam ID: {report.get('examId')}",
        "This is unofficial practice material. It is not an official Mahat examination.",
        "",
    ]
    if report.get("infrastructureError") and report.get("errors") and not report.get("questions"):
        lines.append("Infrastructure error: the exam could not be graded.")
        for error in report["errors"]:
            lines.append(f"- {error}")
        return "\n".join(lines) + "\n"
    selected = report.get("selected") or {}
    lines.extend(
        [
            f"Selected Part A: {selected.get('partA')}",
            f"Selected Part B: {selected.get('partB')}",
            f"Selected Part C: {selected.get('partC')}",
            "",
            f"Automated points: {report.get('automatedPoints')}",
            (
                "Manual-review points: pending"
                if report.get("manualReviewPending")
                else f"Manual-review points: {report.get('manualPoints')}"
            ),
            (
                "Final grade: incomplete. Written answers still require instructor review."
                if not report.get("complete")
                else f"Final grade: {report.get('finalGrade')}"
            ),
            (
                "Completion: unavailable"
                if report.get("completionPercent") is None
                else f"Completion: {report.get('completionPercent')}%"
            ),
            "",
            "PASS means the public tests for that question passed.",
            "PASS does not mean that a written explanation is correct.",
            "UNRESOLVED means the starter or the written answer is still unfinished.",
            "FAIL means a submitted answer fails one or more required tests.",
            "An infrastructure error is not a student status.",
            "",
        ]
    )
    by_section = {"A": [], "B": [], "C": []}
    for row in report.get("questions") or []:
        by_section[row["section"]].append(row)
    for section in ("A", "B", "C"):
        lines.append(f"## Part {section}")
        lines.append("")
        lines.append("| Question | Status | Automated | Manual | Awarded | Tests passed | Tests failed |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- |")
        for row in by_section[section]:
            status = "Infrastructure error" if row.get("infrastructureError") else row.get("status")
            manual = "pending" if row.get("manualPending") else row.get("manualAwarded")
            awarded = "incomplete" if row.get("awarded") is None else row.get("awarded")
            lines.append(
                f"| {row['number']}. {row['title']} | {status} | {row['automatedAwarded']} | "
                f"{manual} | {awarded} | {row.get('testsPassed')} | {row.get('testsFailed')} |"
            )
        lines.append("")
    pending = [
        row["number"]
        for row in report.get("questions") or []
        if row.get("manualPending")
    ]
    if pending:
        lines.append("## Manual review")
        lines.append("")
        lines.append(
            "Instructor review is still required for questions: "
            + ", ".join(str(number) for number in pending)
            + "."
        )
        lines.append("A placeholder check only shows that an answer was started.")
        lines.append("")
    if report.get("errors"):
        lines.append("## Notes")
        lines.append("")
        for error in report["errors"]:
            lines.append(f"- {error}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    exam_root = EXAM_ROOT
    selection_path = exam_root / "selection.json"
    manual_path = exam_root / "manual-grades.json"
    if not selection_path.is_file():
        print("Infrastructure error: selection.json is missing.", file=sys.stderr)
        return 2
    selection = load_json(selection_path)
    manual = load_json(manual_path) if manual_path.is_file() else {"grades": {}}
    report = grade_selected(exam_root, selection, manual)
    reports = REPO_ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    markdown = render_markdown(report)
    (reports / "mock-exam-02-report.md").write_text(markdown, encoding="utf-8")
    (reports / "mock-exam-02-report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(markdown)
    if report.get("infrastructureError"):
        return 2
    if report.get("errors") and not report.get("questions"):
        return 1
    failed = any(row.get("status") == FAIL for row in report.get("questions") or [])
    unresolved = any(row.get("status") == UNRESOLVED for row in report.get("questions") or [])
    if failed or unresolved:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
