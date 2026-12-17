"""Decide whether this checkout must keep unfinished exercise starters.

The teaching branch keeps `raise NotImplementedError` in each starter.
`student/answers` is the checkout used to grade finished programs, so those
starter rules do not apply there. Grade submissions runs on that branch,
on a pull request into that branch, or when an instructor starts it.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANSWERS_BRANCH = "student/answers"


def current_branch() -> str:
    """Branch name for a push, a pull request, or a local checkout."""
    head = os.environ.get("GITHUB_HEAD_REF", "").strip()
    if head:
        return head
    ref_name = os.environ.get("GITHUB_REF_NAME", "").strip()
    if ref_name:
        return ref_name
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip()


def require_unfinished_starters() -> bool:
    """True when this checkout must still be the unfinished student starters."""
    return current_branch() != ANSWERS_BRANCH
