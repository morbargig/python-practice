# Dev container

A dev container is a Python environment that runs inside Visual Studio Code or GitHub Codespaces. It uses Python 3.12, the same version GitHub Actions uses. It creates a virtual environment and installs pytest from [requirements.txt](../requirements.txt).

You do not install Python on your computer when you use this container. You still need Git and a GitHub account when you work in Visual Studio Code. Codespaces already includes Git.

Docker and Codespaces are optional. The local install in [Getting started](../docs/getting-started.md) is enough.

The local install steps stay in [Getting started](../docs/getting-started.md). If you open this dev container, skip the Python install and the virtual environment steps there. `python` in the container terminal is already the course environment.

## What it includes

| Piece | Role |
| --- | --- |
| Python 3.12 | The language. The image is `mcr.microsoft.com/devcontainers/python:3.12-bookworm`. |
| Virtual environment | `/home/vscode/.venv` inside the container. It is not the `.venv` folder in the repository. |
| pytest | Installed from `requirements.txt` into that virtual environment. |
| Python extension | So you can run and debug `exercise.py`, run **Pytest: Closest Test**, and start **Quiz: Closest Quiz** from **Run and Debug**. |

The virtual environment lives in the container home directory. A `.venv` you already created on your computer stays there. Do not commit `.venv`.

## Open it in Visual Studio Code

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) on Windows or macOS. On Linux, install Docker Engine.
2. Install [Visual Studio Code](https://code.visualstudio.com/).
3. Install the [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension.
4. Open the repository folder.
5. When Visual Studio Code asks, choose **Reopen in Container**. If it does not ask, open the Command Palette and run **Dev Containers: Reopen in Container**.
6. Wait until the container finishes. The first start creates the virtual environment and installs pytest.

Check it:

```bash
python --version
python -m pytest practices/01-python-basics/03-input-and-output/exercises/01-print-a-message
```

`python --version` prints Python 3.12. The unfinished exercise fails until you write the program. That failure is expected. The message shows the input, the expected lines, and the printed lines.

## Open it in GitHub Codespaces

1. Open your fork on GitHub.
2. Click **Code**, then **Codespaces**, then **Create codespace on main**.
3. Wait until the codespace finishes. It uses this same configuration.

The GitHub guide is [Creating a codespace for a repository](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository).

## After requirements change

Run this from the repository root:

```bash
python -m pip install -r requirements.txt
```

Or rebuild the container. In Visual Studio Code, run **Dev Containers: Rebuild Container** from the Command Palette.

## Files

| File | What it does |
| --- | --- |
| [devcontainer.json](devcontainer.json) | Selects the Python 3.12 image, the virtual environment, and the editor settings |
| [post-create.sh](post-create.sh) | Creates the virtual environment and installs pytest |
| This page | How to open the environment |
