# Разработка

## Настройка среды

Установите инструменты разработки в виртуальное окружение. CI проверяет Python 3.12 и 3.15 на Linux и Windows.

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

## Команды проверки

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

Используйте типы, явные ошибки и стандартную библиотеку. Обновляйте тесты вместе с примером. Не коммитьте секреты и сгенерированные файлы.
