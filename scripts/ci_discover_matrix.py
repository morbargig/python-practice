#!/usr/bin/env python3
"""Emit a GitHub Actions matrix for the Python practice folders.

CI_DISCOVER_SCOPE:
  root    — one row per module that has exercises, plus challenges.
  module  — one row per subject in CI_MODULE_DIR.

Writes the matrix to $GITHUB_OUTPUT, or prints it when that variable is unset.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ci_subject_order import rank_for, teaching_rank  # noqa: E402

MODULE_RE = re.compile(r"^(\d{2})-")


def repo_root() -> Path:
    for key in ("GITHUB_WORKSPACE", "CI_REPO_ROOT"):
        raw = os.environ.get(key)
        if raw:
            return Path(raw).resolve()
    return Path(__file__).resolve().parents[1]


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


def emit_matrix(include: list[dict[str, str]]) -> None:
    payload = json.dumps({"include": include}, ensure_ascii=False)
    out_file = os.environ.get("GITHUB_OUTPUT")
    if out_file:
        with open(out_file, "a", encoding="utf-8") as handle:
            handle.write("matrix<<MATRIX_JSON_EOF\n")
            handle.write(payload)
            handle.write("\nMATRIX_JSON_EOF\n")
    else:
        print(payload)


def has_exercise_tests(folder: Path) -> bool:
    return any(folder.glob("exercises/*/test_exercise.py")) or (folder / "test_exercise.py").is_file()


def scope_root(root: Path) -> list[dict[str, str]]:
    include: list[dict[str, str]] = []
    practices = root / "practices"
    if practices.is_dir():
        for module in sorted(path for path in practices.iterdir() if path.is_dir()):
            match = MODULE_RE.match(module.name)
            if not match:
                continue
            if not any(has_exercise_tests(subject) for subject in module.iterdir() if subject.is_dir()):
                continue
            number = match.group(1)
            include.append(
                {
                    "key": f"{number}__module",
                    "module_dir": f"practices/{module.name}",
                    "module_number": number,
                    "module_title": heading(module, humanize(module.name)),
                    "job_title": f"{number} · {heading(module, humanize(module.name))}",
                }
            )
    challenges = root / "challenges"
    if challenges.is_dir() and any(
        (path / "test_exercise.py").is_file() for path in challenges.iterdir() if path.is_dir()
    ):
        include.append(
            {
                "key": "challenges__module",
                "module_dir": "challenges",
                "module_number": "99",
                "module_title": "Challenges",
                "job_title": "Challenges",
            }
        )
    if not include:
        raise SystemExit("No practice folders with tests were found.")
    return include


def scope_module(root: Path, module_dir: str) -> list[dict[str, str]]:
    module = root / module_dir
    if not module.is_dir():
        raise SystemExit(f"Module folder not found: {module_dir}")
    module_match = MODULE_RE.match(module.name)
    module_number = module_match.group(1) if module_match else "99"
    module_title = heading(module, "Challenges" if module.name == "challenges" else humanize(module.name))
    ranks = teaching_rank(root)
    subjects = [path for path in module.iterdir() if path.is_dir() and has_exercise_tests(path)]
    subjects.sort(key=lambda path: (rank_for(ranks, f"{module_dir}/{path.name}"), path.name))
    include: list[dict[str, str]] = []
    for position, subject in enumerate(subjects, start=1):
        title = heading(subject, humanize(subject.name))
        job_title = title if title[:1].isdigit() else f"{position:02d} · {title}"
        include.append(
            {
                "key": f"{module_number}__{subject.name}",
                "module_dir": module_dir,
                "module_number": module_number,
                "module_title": module_title,
                "subject_dir": subject.name,
                "subject_path": f"{module_dir}/{subject.name}",
                "subject_title": title,
                "job_title": job_title,
            }
        )
    if not include:
        raise SystemExit(f"No subjects with exercises found in {module_dir}")
    return include


def main() -> None:
    scope = os.environ.get("CI_DISCOVER_SCOPE", "root").strip().lower()
    root = repo_root()
    if scope == "root":
        include = scope_root(root)
    elif scope == "module":
        module_dir = os.environ.get("CI_MODULE_DIR", "").strip()
        if not module_dir:
            raise SystemExit("module scope requires CI_MODULE_DIR")
        include = scope_module(root, module_dir)
    else:
        raise SystemExit(f"Invalid CI_DISCOVER_SCOPE={scope!r}")
    emit_matrix(include)


if __name__ == "__main__":
    main()
