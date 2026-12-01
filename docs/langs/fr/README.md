# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](../../../LICENSE)

![Illustration de couverture du modèle de projet Python](../../assets/python-project-skeleton-readme-cover.png)

## Choisissez une langue

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](../../../README.md) | [English](../en/README.md) | [Español](../es/README.md) | [中文](../zh/README.md) | **Français** | [Deutsch](../de/README.md) |

Code de départ pour les projets Python autonomes. Le type d’application et la logique métier sont définis pendant le développement.

## Prérequis

Python 3.12 ou ultérieur et Git. Utilisez Python 3.15 pour le développement. Aucune dépendance externe à l’exécution.

## Démarrage rapide

<!-- skeleton-only:start -->
Vous créez un projet à partir du modèle ? Consultez le [guide pas à pas](getting-started.md).
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

Créez et activez un environnement virtuel, puis installez les outils de développement.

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

Dans PowerShell, utilisez `.\.venv\Scripts\python.exe` à la place de `python` dans les commandes suivantes.

## API de démonstration

La fonction `repeat(value, count)` répète une chaîne de 0 à 10 fois. Hors de cet intervalle, elle lève `ValueError`. Après installation, exécutez l’exemple avec des arguments depuis la racine.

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

Erreur hors intervalle (code de sortie 1) :

```text
Error: count must be between 0 and 10
```

Sans deux arguments, le programme affiche `Usage: repeat <value> <count>` ; pour un nombre non entier, `Error: count must be an integer`. Dans les deux cas, le code de sortie est 1.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## Documentation

- [Premiers pas](getting-started.md)
- [Développement](development.md)
- [Contribuer](CONTRIBUTING.md)
- [Politique de sécurité](SECURITY.md)

## Retours

- Bugs reproductibles: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- Questions et idées: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  Si le projet vous a été utile, attribuez-lui une étoile sur GitHub pour aider les autres développeurs à le trouver. 🤘
</p>
