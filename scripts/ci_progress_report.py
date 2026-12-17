#!/usr/bin/env python3
"""Merge exercise NDJSON shards into a progress report.

Student statuses are UNRESOLVED, PASS, and FAIL.
An infrastructure error is reported separately and is not a student status.
Completion is PASS divided by the total when every exercise received a student status.
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.append(str(_SCRIPTS))

from ci_subject_order import rank_for, teaching_rank  # noqa: E402

STATUS_LABEL = {
    "UNRESOLVED": "Unresolved",
    "PASS": "Pass",
    "FAIL": "Fail",
}


def load_records(source: Path) -> list[dict]:
    files = [source] if source.is_file() else sorted(source.rglob("*.ndjson"))
    records = []
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
    return records


def is_infrastructure(row: dict) -> bool:
    """True when the row is not one of the three student statuses."""
    if row.get("infrastructure_error"):
        return True
    return row.get("status") not in STATUS_LABEL


def status_label(row: dict) -> str:
    if is_infrastructure(row):
        return "Infrastructure error"
    return STATUS_LABEL[row["status"]]


def summarize(records: list[dict]) -> dict:
    passed = failed = unresolved = infrastructure = 0
    for row in records:
        if is_infrastructure(row):
            infrastructure += 1
            continue
        status = row.get("status")
        if status == "PASS":
            passed += 1
        elif status == "FAIL":
            failed += 1
        elif status == "UNRESOLVED":
            unresolved += 1
    total = len(records)
    if infrastructure:
        percent = None
    else:
        percent = round((passed / total) * 100, 2) if total else 0
    return {
        "total": total,
        "passed": passed,
        "failed": failed,
        "unresolved": unresolved,
        "infrastructure_errors": infrastructure,
        "percent": percent,
    }


def _note(row: dict) -> str:
    detail = str(row.get("detail") or "").strip().replace("\n", " ")
    if len(detail) > 180:
        detail = detail[:177] + "..."
    return detail


def render(records: list[dict], ranks: dict[str, int] | None = None) -> str:
    summary = summarize(records)
    if ranks is None:
        ranks = teaching_rank(Path(__file__).resolve().parents[1])
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in records:
        grouped[(row.get("module_number", ""), row.get("subject_title", ""))].append(row)
    lines = [
        "# Practice progress",
        "",
        f"Total exercises: {summary['total']}",
        f"Passed exercises: {summary['passed']}",
        f"Failed exercises: {summary['failed']}",
        f"Unresolved exercises: {summary['unresolved']}",
        (
            "Completion: unavailable"
            if summary["percent"] is None
            else f"Completion: {summary['percent']}%"
        ),
        "",
        (
            "Completion is omitted because an infrastructure error left some exercises ungraded."
            if summary["percent"] is None
            else "Completion is the number of PASS results divided by the total."
        ),
        "UNRESOLVED means no solution yet, or the starter is still incomplete.",
        "PASS means all required tests passed.",
        "FAIL means a submitted program fails one or more required tests.",
        "A mix of an unfinished starter and incorrect code is FAIL.",
        "",
        f"Infrastructure errors: {summary['infrastructure_errors']}",
        "An infrastructure error is a problem in the tests or the grading setup. It is not a student status.",
        "",
    ]
    ordered_groups = sorted(
        grouped.items(),
        key=lambda item: (
            rank_for(ranks, item[1][0].get("path", "")),
            item[1][0].get("path", ""),
        ),
    )
    for (_number, subject), rows in ordered_groups:
        subject_passed = sum(1 for row in rows if row.get("status") == "PASS" and not is_infrastructure(row))
        subject_failed = sum(1 for row in rows if row.get("status") == "FAIL" and not is_infrastructure(row))
        subject_unresolved = sum(
            1 for row in rows if row.get("status") == "UNRESOLVED" and not is_infrastructure(row)
        )
        lines.append(f"## {subject}")
        lines.append("")
        lines.append(
            f"{subject_passed} passed, {subject_failed} failed, {subject_unresolved} unresolved."
        )
        lines.append("")
        lines.append("| Exercise | Status | Passed | Failed | Note |")
        lines.append("| --- | --- | --- | --- | --- |")
        ordered_rows = sorted(
            rows,
            key=lambda item: (item.get("exercise_number", ""), item.get("exercise_slug", "")),
        )
        for row in ordered_rows:
            title = row.get("exercise_title", row.get("exercise_slug", ""))
            note = _note(row).replace("|", "/")
            lines.append(
                "| "
                f"{title} | {status_label(row)} | "
                f"{row.get('tests_passed', '')} | {row.get('tests_failed', '')} | {note} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "reports")
    destination = Path(sys.argv[2] if len(sys.argv) > 2 else "reports")
    records = load_records(source)
    destination.mkdir(parents=True, exist_ok=True)
    summary = summarize(records)
    report = render(records)
    (destination / "progress-report.md").write_text(report, encoding="utf-8")
    (destination / "progress.json").write_text(
        json.dumps({"summary": summary, "exercises": records}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(report)
    incomplete = summary["failed"] + summary["unresolved"] + summary["infrastructure_errors"]
    return 1 if incomplete else 0


if __name__ == "__main__":
    raise SystemExit(main())
