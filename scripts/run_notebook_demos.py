"""Execute every demonstration code cell in the published notebooks."""

import json
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    ROOT / "practices/01-python-basics/notebook.ipynb",
    ROOT / "practices/02-control-flow/notebook.ipynb",
    ROOT / "practices/03-functions/notebook.ipynb",
    ROOT / "practices/04-data-structures/notebook.ipynb",
)


def run_notebook(notebook_path: Path) -> int:
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    namespace = {}
    demo_count = 0
    for index, cell in enumerate(notebook["cells"], start=1):
        if cell.get("cell_type") != "code":
            continue
        if cell.get("metadata", {}).get("role") != "demo":
            continue
        source = "".join(cell.get("source", []))
        demo_count += 1
        try:
            exec(compile(source, f"{notebook_path.name}:cell{index}", "exec"), namespace, namespace)
        except Exception:
            print(f"{notebook_path.name} demo cell {index} failed")
            traceback.print_exc()
            return 1
    if demo_count < 5:
        print(f"{notebook_path.name} expected at least 5 demo cells, found {demo_count}")
        return 1
    print(f"{notebook_path.name} demonstrations passed ({demo_count} cells)")
    return 0


def main():
    errors = 0
    for notebook_path in NOTEBOOKS:
        if not notebook_path.is_file():
            print(f"Missing notebook {notebook_path}")
            errors += 1
            continue
        errors += run_notebook(notebook_path)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
