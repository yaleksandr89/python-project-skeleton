# Getting started

<!-- skeleton-only:start -->
## Creating a project

Download the default branch ZIP and extract it into a new directory, or create a repository with Use this template. Do not use Fork.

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

## Initialization

Run from the root of the new copy. `--repo` and `--description` are required; `--owner`, `--display`, `--branch` are optional. Without `--apply`, changes are only previewed.

Before installation use Python 3.12 or newer (`python3` instead of `python` if needed). The initializer requires no installed dependencies.

```bash
python tools/initialize.py --help
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project."
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project." --apply
```

Interactive mode: run without arguments; files are written only after confirming `yes`.

```bash
python tools/initialize.py
```

> [!WARNING]
> Review the diff after initialization. Do not retry after a partial write. Remove one-time files only in the derived project.

```bash
git diff --check
git diff
```

## Removing template-only files

Use Local-first commands for a copy without a commit, and GitHub-first for an existing commit.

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

Then install the project and run the checks. Verify the remote before pushing; review attribution and funding when changing owners.
After removing the template-only files, create a virtual environment and install dependencies as described in Development.

[development.md](development.md)

```bash
git add -u
git diff --cached --check
git diff --cached
```

## First commit and push

Local-first: create an empty GitHub repository without initial files. For GitHub-first, the remote already exists; open a PR to master after pushing.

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

[Development](development.md)

## GitHub settings and first CI

GitHub Template Repository copies files, not settings, Secrets or Variables. Configure General, Actions and Advanced Security before the first push; add Rulesets after the first successful CI when check names are known. Available settings depend on visibility, plan and permissions.

Settings use English GitHub UI labels. In Actions select the actual owner; for the tag ruleset use Add target → Include by pattern → `v*`.

### General

| Setting | Value |
| --- | --- |
| Issues | ON |
| Discussions | ON |
| Sponsorships | ON (when funding is configured) |
| Preserve this repository | ON |
| Enable release immutability | ON |
| Wikis | OFF |
| Projects | OFF |
| Allow merge commits | ON |
| Automatically delete head branches | ON |
| Allow squash merging | OFF |
| Allow rebase merging | OFF |
| Allow auto-merge | OFF |
| Template repository | ON (template only), OFF (derived project) |
| Topics | Project-specific |
| Social preview | Project-specific |

### Actions → General

| Setting | Value |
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

| Setting | Protect master | Protect release tags (if used) |
| --- | --- | --- |
| Enforcement status | Active | Active |
| Bypass list | Empty | Empty |
| Target | Default branch | `v*` |
| Restrict creations | OFF | OFF |
| Restrict updates | OFF | ON |
| Restrict deletions | ON | ON |
| Block force pushes | ON | ON |
| Require signed commits | ON | — |
| Require a pull request before merging | ON | — |
| Required approvals (solo maintainer) | 0 | — |
| Allowed merge methods | Merge | — |
| Require status checks to pass | Actual successful checks | — |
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

| Setting | Value |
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
| CodeQL analysis | Not configured |
| Dependabot version updates | Not configured |
| Check runs failure threshold | High or higher / Only errors |

Use Actions → CI → Run workflow to run checks manually. Verify PR and master CI. Expect four quality checks: two Python versions on two operating systems. Do not require nonexistent checks. Do not tag or release temporary smoke projects. A real release requires a separate owner decision.
