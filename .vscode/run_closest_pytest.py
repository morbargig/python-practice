"""Run pytest for the test file or folder closest to the open editor file."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

import pytest  # noqa: E402

SKIP_PARTS = {".git", ".venv", ".pytest_cache", "__pycache__", "node_modules"}


def is_skipped(path: Path) -> bool:
    return any(part in SKIP_PARTS for part in path.parts)


def is_test_file(path: Path) -> bool:
    return path.is_file() and path.suffix == ".py" and path.name.startswith("test_")


def test_files_in(folder: Path) -> list[Path]:
    if not folder.is_dir():
        return []
    return sorted(path for path in folder.glob("test_*.py") if path.is_file())


def folder_has_tests(folder: Path) -> bool:
    if not folder.is_dir() or is_skipped(folder):
        return False
    if test_files_in(folder):
        return True
    for path in folder.rglob("test_*.py"):
        if path.is_file() and not is_skipped(path):
            return True
    return False


def inside_repo(path: Path) -> bool:
    try:
        path.resolve().relative_to(ROOT)
    except ValueError:
        return False
    return True


def closest_target(start: Path) -> Path:
    start = start.resolve()
    if is_test_file(start):
        return start

    folder = start if start.is_dir() else start.parent
    if not folder.exists():
        folder = ROOT

    same_folder = test_files_in(folder)
    if len(same_folder) == 1:
        return same_folder[0]
    if len(same_folder) > 1 or folder_has_tests(folder):
        return folder

    current = folder
    while inside_repo(current) and current != ROOT:
        current = current.parent
        same_folder = test_files_in(current)
        if len(same_folder) == 1:
            return same_folder[0]
        if same_folder or folder_has_tests(current):
            return current

    return ROOT


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def main() -> int:
    raw = sys.argv[1] if len(sys.argv) > 1 else ""
    if not raw or raw == "${file}":
        print("Open an exercise file, a test file, or a folder README, then run Pytest: Closest Test.")
        return 2

    extra = sys.argv[2:]
    target = closest_target(Path(raw))
    print(f"Running pytest on {display_path(target)}")
    return pytest.main([str(target), *extra])


if __name__ == "__main__":
    raise SystemExit(main())
