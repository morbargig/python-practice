"""Execute every demonstration code cell in the Python Basics notebook."""

import json
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "practices/01-python-basics/notebook.ipynb"


def main():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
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
            exec(compile(source, f"{NOTEBOOK.name}:cell{index}", "exec"), namespace, namespace)
        except Exception:
            print(f"Demo cell {index} failed")
            traceback.print_exc()
            return 1
    if demo_count < 5:
        print(f"Expected at least 5 demo cells, found {demo_count}")
        return 1
    print(f"Notebook demonstrations passed ({demo_count} cells)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
