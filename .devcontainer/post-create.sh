#!/bin/bash
set -euo pipefail

if [ ! -x /home/vscode/.venv/bin/python ]; then
  python3 -m venv /home/vscode/.venv
fi

/home/vscode/.venv/bin/python -m pip install --upgrade pip
/home/vscode/.venv/bin/python -m pip install -r requirements.txt
