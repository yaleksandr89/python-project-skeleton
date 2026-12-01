# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](../../../LICENSE)

![Python project template cover](../../assets/python-project-skeleton-readme-cover.png)

## Choose a language

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](../../../README.md) | **English** | [Español](../es/README.md) | [中文](../zh/README.md) | [Français](../fr/README.md) | [Deutsch](../de/README.md) |

Starting code for a standalone Python project. Application type and domain logic are chosen during development.

## Requirements

Python 3.12 or newer and Git. Use Python 3.15 for development. No external runtime dependencies.

## Quick start

<!-- skeleton-only:start -->
Creating a new project from the template? See the [step-by-step guide](getting-started.md).
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

Create and activate a virtual environment, then install the development tools.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

PowerShell (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
```

In PowerShell, use `.\.venv\Scripts\python.exe` instead of `python` in subsequent commands.

## Demonstration API

The `repeat(value, count)` function repeats a string 0 to 10 times. Out-of-range counts raise `ValueError`. Run the example with arguments from the project root after installation.

```bash
python examples/repeat.py "Hi" 3
```

```text
HiHiHi
```

```bash
python examples/repeat.py "Hi" 9
```

```text
HiHiHiHiHiHiHiHiHi
```

```bash
python examples/repeat.py "Hi" 99
```

Out-of-range error (exit code 1):

```text
Error: count must be between 0 and 10
```

An invocation without two arguments prints `Usage: repeat <value> <count>`; a non-integer count prints `Error: count must be an integer`. Both exit with code 1.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## Documentation

- [Getting started](getting-started.md)
- [Development](development.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## Feedback

- Reproducible bugs: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- Questions and ideas: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  If the project was useful, star it on GitHub so other developers can find it more easily. 🤘
</p>
