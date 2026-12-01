# Entwicklung

## Umgebung einrichten

Installieren Sie Entwicklungswerkzeuge in einer virtuellen Umgebung. CI prüft Python 3.12 und 3.15 unter Linux und Windows.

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

## Qualitätsprüfungen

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

Verwenden Sie Typen, explizite Fehler und die Standardbibliothek. Passen Sie beim Ersetzen des Beispiels die Tests an. Committen Sie keine Geheimnisse oder generierten Dateien.
