# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](../../../LICENSE)

![Portada de la plantilla de proyectos Python](../../assets/python-project-skeleton-readme-cover.png)

## Elija un idioma

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](../../../README.md) | [English](../en/README.md) | **Español** | [中文](../zh/README.md) | [Français](../fr/README.md) | [Deutsch](../de/README.md) |

Código inicial para proyectos Python independientes. El tipo de aplicación y la lógica de negocio se eligen durante el desarrollo.

## Requisitos

Python 3.12 o posterior y Git. Use Python 3.15 para desarrollar. Sin dependencias externas de ejecución.

## Inicio rápido

<!-- skeleton-only:start -->
¿Crea un proyecto a partir de la plantilla? Consulte la [guía paso a paso](getting-started.md).
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

Cree y active un entorno virtual e instale las herramientas de desarrollo.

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

En PowerShell, use `.\.venv\Scripts\python.exe` en lugar de `python` en los comandos siguientes.

## API de ejemplo

La función `repeat(value, count)` repite una cadena de 0 a 10 veces. Fuera del intervalo genera `ValueError`. Ejecute el ejemplo con argumentos desde la raíz tras instalar el proyecto.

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

Error fuera del intervalo (código 1):

```text
Error: count must be between 0 and 10
```

Sin dos argumentos muestra `Usage: repeat <value> <count>`; si el número no es entero, `Error: count must be an integer`. Ambos casos terminan con código 1.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## Documentación

- [Primeros pasos](getting-started.md)
- [Desarrollo](development.md)
- [Contribuir](CONTRIBUTING.md)
- [Política de seguridad](SECURITY.md)

## Comentarios y soporte

- Errores reproducibles: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- Preguntas e ideas: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  Si el proyecto le resultó útil, dele una estrella en GitHub para que otros desarrolladores lo encuentren más fácilmente. 🤘
</p>
