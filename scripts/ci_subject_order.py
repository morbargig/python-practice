#!/usr/bin/env python3
"""Teaching order for practice subjects.

Subject folders are not numbered. Alphabetical order puts Arithmetic before
Variables. The order comes from curriculum prerequisites, then the challenges
that belong to that module.
"""

from __future__ import annotations

import json
from pathlib import Path


def curriculum_path(root: Path) -> Path:
    return root / "curriculum" / "metadata" / "curriculum.json"


def teaching_paths(root: Path) -> list[str]:
    """Return subject and challenge paths in the order a student meets them."""
    path = curriculum_path(root)
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    subjects = [item for item in data.get("subjects", []) if item.get("path")]
    by_module: dict[str, list[dict]] = {}
    for subject in subjects:
        by_module.setdefault(subject.get("moduleId", ""), []).append(subject)
    challenges = [item for item in data.get("challenges", []) if item.get("path")]
    ordered: list[str] = []
    seen: set[str] = set()
    module_ids = [module.get("id", "") for module in data.get("modules", [])]
    for module_id in module_ids:
        for subject_path in _topo_paths(by_module.get(module_id, [])):
            if subject_path not in seen:
                ordered.append(subject_path)
                seen.add(subject_path)
        for challenge in challenges:
            if challenge.get("moduleId") != module_id:
                continue
            challenge_path = challenge["path"]
            if challenge_path not in seen:
                ordered.append(challenge_path)
                seen.add(challenge_path)
    for subject in subjects:
        if subject["path"] not in seen:
            ordered.append(subject["path"])
            seen.add(subject["path"])
    for challenge in challenges:
        if challenge["path"] not in seen:
            ordered.append(challenge["path"])
    return ordered


def teaching_rank(root: Path) -> dict[str, int]:
    return {path: index for index, path in enumerate(teaching_paths(root))}


def rank_for(ranks: dict[str, int], folder: str) -> int:
    """Match a subject path or an exercise path inside that subject."""
    best_rank = 10_000
    best_length = -1
    for path, rank in ranks.items():
        if folder == path or folder.startswith(path + "/"):
            if len(path) > best_length:
                best_rank = rank
                best_length = len(path)
    return best_rank


def _topo_paths(subjects: list[dict]) -> list[str]:
    by_id = {subject["id"]: subject for subject in subjects}
    remaining = [subject["id"] for subject in subjects]
    ordered: list[str] = []
    while remaining:
        ready = [
            subject_id
            for subject_id in remaining
            if all(
                prerequisite in ordered or prerequisite not in by_id
                for prerequisite in (by_id[subject_id].get("prerequisites") or [])
            )
        ]
        if not ready:
            ordered.extend(remaining)
            break
        chosen = ready[0]
        ordered.append(chosen)
        remaining.remove(chosen)
    return [by_id[subject_id]["path"] for subject_id in ordered]
