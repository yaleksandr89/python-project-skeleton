# Primeros pasos

<!-- skeleton-only:start -->
## Creación de un proyecto

Descargue el ZIP de la rama principal y extráigalo en un directorio nuevo, o cree un repositorio con Use this template. No use Fork.

[ZIP](https://github.com/yaleksandr89/python-project-skeleton/archive/refs/heads/master.zip) | [Use this template](https://github.com/yaleksandr89/python-project-skeleton/generate)

### Local-first

```bash
cd my-project &&
git init -b master &&
git add -- .
```

### GitHub-first

```bash
git clone -o github git@github.com:example-owner/my-project.git &&
cd my-project &&
git switch -c chore/initialize-project
```

## Inicialización

Ejecute desde la raíz de la nueva copia. `--repo` y `--description` son obligatorios; `--owner`, `--display`, `--branch` son opcionales. Sin `--apply` solo se muestran los cambios.

Antes de instalar, use Python 3.12 o posterior (`python3` en lugar de `python` si es necesario). El inicializador no requiere dependencias instaladas.

```bash
python tools/initialize.py --help
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project."
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project." --apply
```

Modo interactivo: ejecute sin argumentos; solo escribe tras confirmar `yes`.

```bash
python tools/initialize.py
```

> [!WARNING]
> Revise el diff tras inicializar. No repita la operación tras una escritura parcial. Elimine los archivos de un solo uso únicamente en el proyecto derivado.

```bash
git diff --check
git diff
```

## Eliminación de archivos de la plantilla

Use Local-first si no hay commit y GitHub-first si ya existe un commit.

### Local-first (Bash / Git Bash)

```bash
git rm --cached -- tools/initialize.py tests/test_initializer.py &&
rm -- tools/initialize.py tests/test_initializer.py &&
git rm --cached --ignore-unmatch -- docs/assets/python-project-skeleton-readme-cover.png &&
if [ -f docs/assets/python-project-skeleton-readme-cover.png ]; then
  rm -- docs/assets/python-project-skeleton-readme-cover.png
fi
```

### GitHub-first (Bash / Git Bash)

```bash
git rm -- tools/initialize.py tests/test_initializer.py &&
git rm --ignore-unmatch -- docs/assets/python-project-skeleton-readme-cover.png
```

Instale el proyecto y ejecute las comprobaciones. Verifique el remoto antes del push; revise atribución y financiación al cambiar de propietario.
Tras eliminar los archivos de la plantilla, cree un entorno virtual e instale las dependencias según Desarrollo.

[development.md](development.md)

```bash
git add -u
git diff --cached --check
git diff --cached
```

## Primer commit y push

Local-first: cree un repositorio vacío en GitHub sin archivos iniciales. En GitHub-first ya existe el remoto; abra un PR a master tras el push.

### Local-first

```bash
git commit -S -m "feat: инициализировать Python-проект"
git remote add github git@github.com:example-owner/my-project.git
git remote -v
```

```bash
git push -u github master
```

### GitHub-first

```bash
git commit -S -m "feat: инициализировать Python-проект"
git remote -v
```

```bash
git push -u github chore/initialize-project
```
<!-- skeleton-only:end -->

[Desarrollo](development.md)

## Configuración de GitHub y primer CI

GitHub Template Repository copia archivos, no ajustes, Secrets ni Variables. Configure General, Actions y Advanced Security antes del primer push; añada Rulesets tras el primer CI correcto cuando conozca los nombres de checks. La disponibilidad depende de visibilidad, plan y permisos.

Los ajustes conservan los nombres en inglés de la interfaz de GitHub. En Actions elija al propietario real; para etiquetas use Add target → Include by pattern → `v*`.

### General

| Ajuste | Valor |
| --- | --- |
| Issues | ON |
| Discussions | ON |
| Sponsorships | ON (si hay financiación configurada) |
| Preserve this repository | ON |
| Enable release immutability | ON |
| Wikis | OFF |
| Projects | OFF |
| Allow merge commits | ON |
| Automatically delete head branches | ON |
| Allow squash merging | OFF |
| Allow rebase merging | OFF |
| Allow auto-merge | OFF |
| Template repository | ON (solo plantilla), OFF (proyecto derivado) |
| Topics | Según el proyecto |
| Social preview | Según el proyecto |

### Actions → General

| Ajuste | Valor |
| --- | --- |
| Allow OWNER, and select non-OWNER, actions and reusable workflows | ON |
| Allow actions created by GitHub | OFF |
| Allow actions by Marketplace verified creators | OFF |
| Require actions to be pinned to a full-length commit SHA | ON |
| Check, workflow run, status, artifact and log retention | 90 days |
| Require approval for all external contributors | ON |
| Read repository contents and packages permissions | ON |
| Allow GitHub Actions to create and approve pull requests | OFF |

Allow or block specified actions and reusable workflows:

```text
actions/checkout@*,
actions/setup-python@*
```

### Rulesets

| Ajuste | Protect master | Protect release tags (si se usan) |
| --- | --- | --- |
| Enforcement status | Active | Active |
| Bypass list | Vacío | Vacío |
| Target | Rama principal | `v*` |
| Restrict creations | OFF | OFF |
| Restrict updates | OFF | ON |
| Restrict deletions | ON | ON |
| Block force pushes | ON | ON |
| Require signed commits | ON | — |
| Require a pull request before merging | ON | — |
| Required approvals (un responsable) | 0 | — |
| Allowed merge methods | Merge | — |
| Require status checks to pass | Checks correctos reales | — |
| Require branches to be up to date before merging | ON | — |
| Require extra approval for unattributed changes | OFF | — |
| Require linear history | OFF | — |
| Require merge queue | OFF | — |
| Require review from Code Owners | OFF | — |

```text
ubuntu-latest / Python 3.12 / Quality checks
ubuntu-latest / Python 3.15 / Quality checks
windows-latest / Python 3.12 / Quality checks
windows-latest / Python 3.15 / Quality checks
```

### Advanced Security

| Ajuste | Valor |
| --- | --- |
| Private vulnerability reporting | ON |
| Dependency graph | ON |
| Dependabot alerts | ON |
| Secret Protection | ON |
| Push protection | ON |
| Automatic dependency submission | Disabled |
| Dependabot security updates | OFF |
| Grouped security updates | OFF |
| Malware alerts | OFF |
| AI Scan for repositories | OFF |
| AI Scan for pull requests | OFF |
| Scan for AI applications | OFF |
| Copilot Autofix | OFF |
| Agentic autofix | OFF |
| CodeQL analysis | Sin configurar |
| Dependabot version updates | Sin configurar |
| Check runs failure threshold | High or higher / Only errors |

Use Actions → CI → Run workflow para ejecutar CI manualmente. Compruebe CI en PR y master. Se esperan cuatro controles: dos versiones de Python en dos sistemas. No exija checks inexistentes. No cree etiquetas ni releases en proyectos de prueba temporales. Un release real requiere una decisión del propietario.
