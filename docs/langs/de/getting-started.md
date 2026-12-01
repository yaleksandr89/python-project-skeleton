# Erste Schritte

<!-- skeleton-only:start -->
## Projekt erstellen

Laden Sie das ZIP des Standardbranches herunter und entpacken Sie es in ein neues Verzeichnis, oder erstellen Sie ein Repository über Use this template. Verwenden Sie keinen Fork.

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

## Initialisierung

Führen Sie die Befehle im Stamm der neuen Kopie aus. `--repo` und `--description` sind erforderlich; `--owner`, `--display`, `--branch` sind optional. Ohne `--apply` werden Änderungen nur angezeigt.

Verwenden Sie vor der Installation Python 3.12 oder neuer (bei Bedarf `python3` statt `python`). Der Initializer benötigt keine installierten Abhängigkeiten.

```bash
python tools/initialize.py --help
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project."
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project." --apply
```

Interaktiver Modus: ohne Argumente starten; Dateien werden erst nach Bestätigung mit `yes` geschrieben.

```bash
python tools/initialize.py
```

> [!WARNING]
> Prüfen Sie nach der Initialisierung den Diff. Wiederholen Sie den Vorgang nach einem Teilschreibfehler nicht. Entfernen Sie einmalig benötigte Dateien nur im abgeleiteten Projekt.

```bash
git diff --check
git diff
```

## Vorlagendateien entfernen

Nutzen Sie Local-first ohne vorhandenen Commit und GitHub-first bei einem vorhandenen Commit.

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

Installieren Sie anschließend das Projekt und führen Sie die Prüfungen aus. Prüfen Sie vor dem Push das Remote; bei Besitzerwechsel auch Urheberangabe und Finanzierung.
Erstellen Sie nach dem Entfernen der Vorlagendateien eine virtuelle Umgebung und installieren Sie die Abhängigkeiten wie unter Entwicklung beschrieben.

[development.md](development.md)

```bash
git add -u
git diff --cached --check
git diff --cached
```

## Erster Commit und Push

Local-first: Erstellen Sie ein leeres GitHub-Repository ohne Startdateien. Bei GitHub-first ist das Remote bereits vorhanden; öffnen Sie nach dem Push einen PR nach master.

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

[Entwicklung](development.md)

## GitHub-Einstellungen und erster CI-Lauf

GitHub Template Repository kopiert Dateien, keine Einstellungen, Secrets oder Variables. Konfigurieren Sie General, Actions und Advanced Security vor dem ersten Push; fügen Sie Rulesets nach dem ersten erfolgreichen CI hinzu, wenn die Check-Namen feststehen. Verfügbarkeit hängt von Sichtbarkeit, Tarif und Rechten ab.

Die Einstellungen verwenden englische GitHub-UI-Bezeichnungen. Wählen Sie in Actions den tatsächlichen Besitzer; für Tags nutzen Sie Add target → Include by pattern → `v*`.

### General

| Einstellung | Wert |
| --- | --- |
| Issues | ON |
| Discussions | ON |
| Sponsorships | ON (bei konfigurierter Finanzierung) |
| Preserve this repository | ON |
| Enable release immutability | ON |
| Wikis | OFF |
| Projects | OFF |
| Allow merge commits | ON |
| Automatically delete head branches | ON |
| Allow squash merging | OFF |
| Allow rebase merging | OFF |
| Allow auto-merge | OFF |
| Template repository | ON (nur Vorlage), OFF (abgeleitetes Projekt) |
| Topics | Projektspezifisch |
| Social preview | Projektspezifisch |

### Actions → General

| Einstellung | Wert |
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

| Einstellung | Protect master | Protect release tags (falls verwendet) |
| --- | --- | --- |
| Enforcement status | Active | Active |
| Bypass list | Leer | Leer |
| Target | Standardbranch | `v*` |
| Restrict creations | OFF | OFF |
| Restrict updates | OFF | ON |
| Restrict deletions | ON | ON |
| Block force pushes | ON | ON |
| Require signed commits | ON | — |
| Require a pull request before merging | ON | — |
| Required approvals (ein Maintainer) | 0 | — |
| Allowed merge methods | Merge | — |
| Require status checks to pass | Tatsächlich erfolgreiche Checks | — |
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

| Einstellung | Wert |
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
| CodeQL analysis | Nicht konfiguriert |
| Dependabot version updates | Nicht konfiguriert |
| Check runs failure threshold | High or higher / Only errors |

Starten Sie CI manuell über Actions → CI → Run workflow. Prüfen Sie PR- und master-CI. Erwartet werden vier Qualitätsprüfungen: zwei Python-Versionen auf zwei Betriebssystemen. Verlangen Sie keine fehlenden Checks. Erstellen Sie keine Tags oder Releases für temporäre Smoke-Projekte. Ein echter Release erfordert eine Entscheidung des Besitzers.
