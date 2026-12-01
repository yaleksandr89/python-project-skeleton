# Contribuer

## Choisissez une langue

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](https://github.com/yaleksandr89/python-project-skeleton/blob/master/.github/CONTRIBUTING.md) | [English](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/en/CONTRIBUTING.md) | [Español](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/es/CONTRIBUTING.md) | [中文](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/zh/CONTRIBUTING.md) | **Français** | [Deutsch](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/de/CONTRIBUTING.md) |

Signalez les bugs dans [Issues](https://github.com/yaleksandr89/python-project-skeleton/issues) ; pour les vulnérabilités, suivez la [politique de sécurité](https://github.com/yaleksandr89/python-project-skeleton/security/policy).

## Avant d’ouvrir une PR

- Discutez des changements importants d’API, de compatibilité, de dépendances et de sécurité avant leur mise en œuvre.
- Créez une branche dédiée et utilisez des Conventional Commits signés avec une description en russe.
- Examinez le diff complet, lancez les vérifications et indiquez les résultats et limites réels.
- Synchronisez les six langues ; utilisez uniquement des données synthétiques.
- Ne divulguez ni secrets ni détails de vulnérabilités dans les issues publics.

Voir [Développement](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/fr/development.md) pour les commandes et règles de code.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

Dans PowerShell, utilisez `.\.venv\Scripts\python.exe` à la place de `python` dans les commandes suivantes.

```bash
git diff --check
```
