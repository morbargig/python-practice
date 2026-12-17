#!/usr/bin/env python3
"""Grade every practice subject on this checkout, then write the progress report.

This is the local grading command. On the teaching branch the starters are
unfinished, so this command fails. That failure is expected there.
Repository integrity is `python scripts/validate_repo.py` and `python -m pytest tests`.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    env = os.environ.copy()
    env["CI_REPO_ROOT"] = str(ROOT)
    env["CI_DISCOVER_SCOPE"] = "root"
    modules = subprocess.run(
        [sys.executable, str(ROOT / "scripts/ci_discover_matrix.py")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    import json

    module_rows = json.loads(modules.stdout)["include"]
    shard_dir = ROOT / "reports" / "local-shards"
    if shard_dir.exists():
        for old in shard_dir.glob("*.ndjson"):
            old.unlink()
    shard_dir.mkdir(parents=True, exist_ok=True)
    failed = 0
    for module in module_rows:
        subject_env = env.copy()
        subject_env["CI_DISCOVER_SCOPE"] = "module"
        subject_env["CI_MODULE_DIR"] = module["module_dir"]
        subjects = subprocess.run(
            [sys.executable, str(ROOT / "scripts/ci_discover_matrix.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
            env=subject_env,
            check=True,
        )
        for subject in json.loads(subjects.stdout)["include"]:
            print(f"\n== {subject['job_title']} ==", flush=True)
            run_env = env.copy()
            run_env.update(
                {
                    "CI_SUBJECT_PATH": str(ROOT / subject["subject_path"]),
                    "CI_RESULT_NDJSON": str(shard_dir / f"{subject['key']}.ndjson"),
                    "CI_MODULE_NUMBER": subject["module_number"],
                    "CI_MODULE_TITLE": subject["module_title"],
                    "CI_SUBJECT_TITLE": subject["subject_title"],
                }
            )
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/ci_run_subject.py")],
                cwd=ROOT,
                env=run_env,
                check=False,
            )
            if result.returncode != 0:
                failed += 1
    report = subprocess.run(
        [sys.executable, str(ROOT / "scripts/ci_progress_report.py"), str(shard_dir), str(ROOT / "reports")],
        cwd=ROOT,
        check=False,
    )
    return 1 if failed or report.returncode != 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
