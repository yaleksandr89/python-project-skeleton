# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](LICENSE)

![Обложка шаблона Python-проекта](docs/assets/python-project-skeleton-readme-cover.png)

## Выберите язык

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| **Русский** | [English](docs/langs/en/README.md) | [Español](docs/langs/es/README.md) | [中文](docs/langs/zh/README.md) | [Français](docs/langs/fr/README.md) | [Deutsch](docs/langs/de/README.md) |

Стартовый код самостоятельного Python-проекта. Тип приложения и предметная логика выбираются при разработке.

## Требования

Python 3.12 или новее и Git. Для разработки используйте Python 3.15. Внешних runtime-зависимостей нет.

## Быстрый старт

<!-- skeleton-only:start -->
Создаёте новый проект из шаблона? См. [пошаговую инструкцию](docs/langs/ru/getting-started.md).
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

Создайте и активируйте виртуальное окружение, затем установите инструменты разработки.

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

В PowerShell вместо `python` в последующих командах используйте `.\.venv\Scripts\python.exe`.

## Демонстрационный API

Функция `repeat(value, count)` повторяет строку от 0 до 10 раз. При выходе за диапазон возникает `ValueError`. Запустите пример с аргументами из корня проекта после установки.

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

Ошибка при выходе за диапазон (код 1):

```text
Error: count must be between 0 and 10
```

Вызов без двух аргументов выводит `Usage: repeat <value> <count>`; нецелое число — `Error: count must be an integer`. В обоих случаях код завершения 1.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## Документация

- [Начало работы](docs/langs/ru/getting-started.md)
- [Разработка](docs/langs/ru/development.md)
- [Участие в разработке](.github/CONTRIBUTING.md)
- [Политика безопасности](.github/SECURITY.md)

## Обратная связь

- Воспроизводимые ошибки: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- Вопросы и идеи: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  Если проект оказался полезен, поставьте звезду на GitHub — так его будет проще найти другим разработчикам. 🤘
</p>
