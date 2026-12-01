# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](../../../LICENSE)

![Titelbild der Python-Projektvorlage](../../assets/python-project-skeleton-readme-cover.png)

## Sprache auswählen

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](../../../README.md) | [English](../en/README.md) | [Español](../es/README.md) | [中文](../zh/README.md) | [Français](../fr/README.md) | **Deutsch** |

Startcode für eigenständige Python-Projekte. Anwendungstyp und Fachlogik werden bei der Entwicklung festgelegt.

## Voraussetzungen

Python 3.12 oder neuer und Git. Verwenden Sie Python 3.15 zur Entwicklung. Keine externen Laufzeitabhängigkeiten.

## Schnellstart

<!-- skeleton-only:start -->
Erstellen Sie ein Projekt aus der Vorlage? Lesen Sie die [Schritt-für-Schritt-Anleitung](getting-started.md).
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

Erstellen und aktivieren Sie eine virtuelle Umgebung und installieren Sie die Entwicklungswerkzeuge.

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

Verwenden Sie in PowerShell für die folgenden Befehle `.\.venv\Scripts\python.exe` statt `python`.

## Beispiel-API

Die Funktion `repeat(value, count)` wiederholt eine Zeichenfolge 0 bis 10 Mal. Außerhalb des Bereichs löst sie `ValueError` aus. Führen Sie das Beispiel nach der Installation mit Argumenten im Projektstamm aus.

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

Fehler außerhalb des Bereichs (Exitcode 1):

```text
Error: count must be between 0 and 10
```

Ohne zwei Argumente erscheint `Usage: repeat <value> <count>`, bei einer nicht ganzzahligen Anzahl `Error: count must be an integer`. Beide Fälle enden mit Exitcode 1.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## Dokumentation

- [Erste Schritte](getting-started.md)
- [Entwicklung](development.md)
- [Mitwirken](CONTRIBUTING.md)
- [Sicherheitsrichtlinie](SECURITY.md)

## Feedback

- Reproduzierbare Fehler: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- Fragen und Ideen: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  Wenn das Projekt hilfreich war, geben Sie ihm einen Stern auf GitHub, damit andere Entwickler es leichter finden. 🤘
</p>
