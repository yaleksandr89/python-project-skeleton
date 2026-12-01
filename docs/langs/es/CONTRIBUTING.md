# Contribuir

## Elija un idioma

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](https://github.com/yaleksandr89/python-project-skeleton/blob/master/.github/CONTRIBUTING.md) | [English](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/en/CONTRIBUTING.md) | **Español** | [中文](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/zh/CONTRIBUTING.md) | [Français](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/fr/CONTRIBUTING.md) | [Deutsch](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/de/CONTRIBUTING.md) |

Comunique errores en [Issues](https://github.com/yaleksandr89/python-project-skeleton/issues); para vulnerabilidades, siga la [política de seguridad](https://github.com/yaleksandr89/python-project-skeleton/security/policy).

## Antes de abrir un PR

- Debata los cambios sustanciales de API, compatibilidad, dependencias y seguridad antes de implementarlos.
- Cree una rama para la tarea y use Conventional Commits firmados con descripciones en ruso.
- Revise el diff completo, ejecute las comprobaciones y comunique los resultados y limitaciones reales.
- Sincronice los seis idiomas; use únicamente datos sintéticos.
- No revele secretos ni detalles de vulnerabilidades en issues públicos.

Consulte [Desarrollo](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/es/development.md) para conocer los comandos y las reglas de código.

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

En PowerShell, use `.\.venv\Scripts\python.exe` en lugar de `python` en los comandos siguientes.

```bash
git diff --check
```
