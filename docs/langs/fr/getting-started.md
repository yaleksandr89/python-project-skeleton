# Premiers pas

<!-- skeleton-only:start -->
## Création d’un projet

Téléchargez le ZIP de la branche principale et extrayez-le dans un nouveau dossier, ou créez un dépôt avec Use this template. N’utilisez pas Fork.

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

## Initialisation

Exécutez depuis la racine de la nouvelle copie. `--repo` et `--description` sont obligatoires ; `--owner`, `--display`, `--branch` sont facultatifs. Sans `--apply`, les modifications sont seulement affichées.

Avant l’installation, utilisez Python 3.12 ou ultérieur (`python3` au lieu de `python` si nécessaire). L’initialiseur ne nécessite aucune dépendance installée.

```bash
python tools/initialize.py --help
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project."
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project." --apply
```

Mode interactif : lancez sans arguments ; l’écriture nécessite la confirmation `yes`.

```bash
python tools/initialize.py
```

> [!WARNING]
> Examinez le diff après initialisation. Ne relancez pas après une écriture partielle. Supprimez les fichiers à usage unique uniquement dans le projet dérivé.

```bash
git diff --check
git diff
```

## Suppression des fichiers du modèle

Utilisez Local-first en l’absence de commit et GitHub-first si un commit existe.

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

Installez ensuite le projet et lancez les contrôles. Vérifiez le dépôt distant avant le push ; contrôlez l’attribution et le financement en cas de changement de propriétaire.
Après avoir supprimé les fichiers du modèle, créez un environnement virtuel et installez les dépendances comme indiqué dans Développement.

[development.md](development.md)

```bash
git add -u
git diff --cached --check
git diff --cached
```

## Premier commit et push

Local-first : créez un dépôt GitHub vide, sans fichiers initiaux. En GitHub-first, le dépôt distant existe déjà ; ouvrez une PR vers master après le push.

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

[Développement](development.md)

## Paramètres GitHub et premier CI

GitHub Template Repository copie les fichiers, pas les réglages, Secrets ou Variables. Configurez General, Actions et Advanced Security avant le premier push ; ajoutez Rulesets après le premier CI réussi lorsque les noms des checks sont connus. Les réglages disponibles dépendent de la visibilité, du forfait et des droits.

Les paramètres conservent les libellés anglais de GitHub. Dans Actions choisissez le propriétaire réel ; pour les tags utilisez Add target → Include by pattern → `v*`.

### General

| Paramètre | Valeur |
| --- | --- |
| Issues | ON |
| Discussions | ON |
| Sponsorships | ON (si le financement est configuré) |
| Preserve this repository | ON |
| Enable release immutability | ON |
| Wikis | OFF |
| Projects | OFF |
| Allow merge commits | ON |
| Automatically delete head branches | ON |
| Allow squash merging | OFF |
| Allow rebase merging | OFF |
| Allow auto-merge | OFF |
| Template repository | ON (modèle uniquement), OFF (projet dérivé) |
| Topics | Selon le projet |
| Social preview | Selon le projet |

### Actions → General

| Paramètre | Valeur |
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

| Paramètre | Protect master | Protect release tags (si utilisés) |
| --- | --- | --- |
| Enforcement status | Active | Active |
| Bypass list | Vide | Vide |
| Target | Branche principale | `v*` |
| Restrict creations | OFF | OFF |
| Restrict updates | OFF | ON |
| Restrict deletions | ON | ON |
| Block force pushes | ON | ON |
| Require signed commits | ON | — |
| Require a pull request before merging | ON | — |
| Required approvals (un responsable) | 0 | — |
| Allowed merge methods | Merge | — |
| Require status checks to pass | Checks réussis réels | — |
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

| Paramètre | Valeur |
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
| CodeQL analysis | Non configuré |
| Dependabot version updates | Non configuré |
| Check runs failure threshold | High or higher / Only errors |

Utilisez Actions → CI → Run workflow pour lancer manuellement CI. Vérifiez CI sur PR et master. Quatre contrôles sont attendus : deux versions de Python et deux systèmes. N’exigez pas de checks inexistants. Ne créez ni tag ni release pour les projets smoke temporaires. Une vraie release exige une décision du propriétaire.
