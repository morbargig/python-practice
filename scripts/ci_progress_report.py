#!/usr/bin/env python3
"""Merge exercise NDJSON shards into a progress report.

Three statuses are used:

- Not started: the starter is still incomplete.
- Practice complete: the public tests passed.
- Needs another try: the program ran and a public test failed.

Concept understood is not in this report. A passing test does not show
that the student can explain the logic.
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
    "pass": "Practice complete",
    "not_started": "Not started",
    "fail": "Needs another try",
    "skipped": "Not started",
}


def load_records(source: Path) -> list[dict]:
    files = [source] if source.is_file() else sorted(source.rglob("*.ndjson"))
    records = []
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
    return records


def status_label(status: str) -> str:
    return STATUS_LABEL.get(status, "Needs another try")


def summarize(records: list[dict]) -> dict:
    passed = sum(1 for row in records if row.get("status") == "pass")
    not_started = sum(1 for row in records if row.get("status") in ("not_started", "skipped"))
    failed = sum(1 for row in records if row.get("status") == "fail")
    other = len(records) - passed - not_started - failed
    failed += other
    total = len(records)
    percent = round((passed / total) * 100, 2) if total else 0
    return {
        "passed": passed,
        "not_started": not_started,
        "failed": failed,
        "total": total,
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
        (
            f"{summary['passed']} practice complete, "
            f"{summary['failed']} need another try, "
            f"{summary['not_started']} not started, "
            f"{summary['total']} exercises, {summary['percent']}%."
        ),
        "",
        "Practice complete means the public tests passed.",
        "It does not mean the concept is understood.",
        "Concept understood means you can explain the steps and show the logic.",
        "",
        "Not started means the starter is still incomplete.",
        "Needs another try means a public test failed after the program ran.",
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
        subject_passed = sum(1 for row in rows if row.get("status") == "pass")
        subject_open = len(rows) - subject_passed
        lines.append(f"## {subject}")
        lines.append("")
        lines.append(f"{subject_passed} practice complete, {subject_open} still open.")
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
                f"{title} | {status_label(row.get('status', ''))} | "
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
    incomplete = summary["failed"] + summary["not_started"]
    return 1 if incomplete else 0


if __name__ == "__main__":
    raise SystemExit(main())
