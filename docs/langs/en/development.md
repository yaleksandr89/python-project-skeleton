# Development

## Environment setup

Install development tools in a virtual environment. CI checks Python 3.12 and 3.15 on Linux and Windows.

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

## Quality checks

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

PowerShell (Windows):

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m pip check
```

Use typed interfaces, explicit errors and the standard library. Update tests when replacing the example. Do not commit secrets or generated files.
