"""Create the course virtual environment when it is missing."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE_VENV = ROOT / ".venv"
CONTAINER_VENV = Path("/home/vscode/.venv")
REQUIREMENTS = ROOT / "requirements.txt"


def venv_python(venv_dir: Path) -> Path:
    if os.name == "nt":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def python_works(python: Path) -> bool:
    return python.is_file()


def link_container_venv() -> None:
    if WORKSPACE_VENV.exists() or WORKSPACE_VENV.is_symlink():
        return
    if python_works(venv_python(CONTAINER_VENV)):
        WORKSPACE_VENV.symlink_to(CONTAINER_VENV, target_is_directory=True)
        print(f"Linked .venv to {CONTAINER_VENV}")


def create_workspace_venv() -> None:
    print("Creating .venv")
    subprocess.check_call([sys.executable, "-m", "venv", str(WORKSPACE_VENV)])


def pytest_installed(python: Path) -> bool:
    result = subprocess.run(
        [str(python), "-c", "import pytest"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return result.returncode == 0


def install_requirements(python: Path) -> None:
    print("Installing pytest into the virtual environment")
    subprocess.check_call(
        [str(python), "-m", "pip", "install", "-r", str(REQUIREMENTS)]
    )


def main() -> int:
    link_container_venv()
    python = venv_python(WORKSPACE_VENV)
    if not python_works(python):
        create_workspace_venv()
        python = venv_python(WORKSPACE_VENV)
    if not python_works(python):
        print("Could not create the virtual environment Python.")
        return 1
    if not pytest_installed(python):
        install_requirements(python)
    print(f"Using {python}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
