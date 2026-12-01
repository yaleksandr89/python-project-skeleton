# Développement

## Configuration de l’environnement

Installez les outils de développement dans un environnement virtuel. Le CI vérifie Python 3.12 et 3.15 sur Linux et Windows.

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

## Contrôles qualité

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

Utilisez des types, des erreurs explicites et la bibliothèque standard. Adaptez les tests lors du remplacement de l’exemple. Ne commitez ni secrets ni fichiers générés.
