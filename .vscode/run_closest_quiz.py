"""Open the quiz closest to the open editor file."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
for path in (ROOT, SCRIPTS):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from run_quiz import main as run_quiz_main  # noqa: E402


def inside_repo(path: Path) -> bool:
    try:
        path.resolve().relative_to(ROOT)
    except ValueError:
        return False
    return True


def closest_quiz_folder(start: Path) -> Path | None:
    start = start.resolve()
    folder = start if start.is_dir() else start.parent
    if not folder.exists():
        return None

    current = folder
    while inside_repo(current):
        if (current / "quiz.json").is_file():
            return current
        if current == ROOT:
            break
        current = current.parent
    return None


def display_path(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def main() -> int:
    raw = sys.argv[1] if len(sys.argv) > 1 else ""
    if not raw or raw == "${file}":
        print(
            "Open a quiz file, such as exercise.py, quiz.json, or README.md, "
            "then run Quiz: Closest Quiz."
        )
        return 2

    extra = sys.argv[2:]
    folder = closest_quiz_folder(Path(raw))
    if folder is None:
        print(
            "This file is not inside a quiz folder. "
            "Open a folder that contains quiz.json, then run Quiz: Closest Quiz."
        )
        return 2

    print(f"Opening quiz in {display_path(folder)}")
    return run_quiz_main([str(folder), *extra])


if __name__ == "__main__":
    raise SystemExit(main())
