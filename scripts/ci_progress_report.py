#!/usr/bin/env python3
"""Merge exercise NDJSON shards into a progress report."""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ci_subject_order import rank_for, teaching_rank  # noqa: E402


def load_records(source: Path) -> list[dict]:
    files = [source] if source.is_file() else sorted(source.rglob("*.ndjson"))
    records = []
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
    return records


def icon(status: str) -> str:
    if status == "pass":
        return "pass"
    if status == "skipped":
        return "not started"
    return "fail"


def main() -> int:
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "reports")
    destination = Path(sys.argv[2] if len(sys.argv) > 2 else "reports")
    records = load_records(source)
    destination.mkdir(parents=True, exist_ok=True)
    passed = sum(1 for row in records if row.get("status") == "pass")
    failed = sum(1 for row in records if row.get("status") == "fail")
    total = passed + failed
    percent = round((passed / total) * 100, 2) if total else 0
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in records:
        grouped[(row.get("module_number", ""), row.get("subject_title", ""))].append(row)
    ranks = teaching_rank(Path(__file__).resolve().parents[1])
    lines = [
        "# Practice progress",
        "",
        f"{passed} passed, {failed} failed, {total} exercises, {percent}%.",
        "",
        "A failed exercise is still the starter, or the printed lines do not match.",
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
        lines.append(f"## {subject}")
        lines.append("")
        lines.append("| Exercise | Result |")
        lines.append("| --- | --- |")
        for row in sorted(rows, key=lambda item: (item.get("exercise_number", ""), item.get("exercise_slug", ""))):
            lines.append(
                f"| {row.get('exercise_title', row.get('exercise_slug', ''))} | {icon(row.get('status', ''))} |"
            )
        lines.append("")
    report = "\n".join(lines)
    (destination / "progress-report.md").write_text(report, encoding="utf-8")
    (destination / "progress.json").write_text(
        json.dumps(
            {
                "summary": {"passed": passed, "failed": failed, "total": total, "percent": percent},
                "exercises": records,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(report)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
