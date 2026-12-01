# Desarrollo

## Configuración del entorno

Instale las herramientas en un entorno virtual. CI comprueba Python 3.12 y 3.15 en Linux y Windows.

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

## Comprobaciones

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

Use tipos, errores explícitos y la biblioteca estándar. Actualice las pruebas al sustituir el ejemplo. No incluya secretos ni archivos generados en Git.
