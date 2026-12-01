# Repository agent contract

## Purpose and compatibility

- Standalone Python project with replaceable sample code. The replaceable `project_example` package and `examples/repeat.py` are demonstrations, not permanent domain API. No application entry point in the root. Read code, tests and canonical Russian docs before changing it.
- Python >=3.12; development target Python 3.15, CI checks 3.12 and 3.15 on Linux and Windows. Use typed interfaces, English identifiers, explicit errors, standard library first and side-effect-free imports. Follow the configured Ruff rules and formatter. No runtime dependencies by default. setuptools is the build backend; pytest and Ruff are development tools. New dependencies, framework, persistence, CLI/HTTP application, Docker or platform require owner approval.
- Keep `src/` layout; package `project_example` is a neutral replaceable sample, independent of distribution name.

## Checks and security

- From an activated local virtual environment: `python -m pip install -r requirements-dev.txt`, `python -m ruff check .`, `python -m ruff format --check .`, `python -m pytest`, `python -m pip check`. Run meaningful success, failure and regression tests. No external coverage uploads or public coverage badges. Ignore generated state and secrets. Before writes inspect entrypoints, effective user, ownership and side effects; use isolated synthetic fixtures, no real secrets or production/shared data. No broad chmod/chown/delete; consume full output before assertions with pipefail. Mark unexecuted checks NOT RUN.

<!-- skeleton-only:start -->
## Template lifecycle

- This repository is a GitHub template, not a released application or PyPI library. Do not publish the template.
- Standard-library initializer transforms the current files using an explicit path allowlist and contextual identity substitutions. No persistent preimages, content map, network, subprocesses, Git mutations or automatic self-removal. Support preview/apply, Local-first and GitHub-first. Reject invalid or repeated initialization and unsafe paths/links; protect observed changes during the invocation, stage replacements and disclose partial writes. Do not claim batch atomicity or protection from hostile concurrent filesystem changes. Remove initializer tooling and optional cover only in the derived project through reviewed Git changes.
<!-- skeleton-only:end -->

## Documentation and Git

- Canonical RU README, `.github/CONTRIBUTING.md`, `.github/SECURITY.md`, thematic `docs/langs/ru/`; complete EN/ES/ZH/FR/DE counterparts. Preserve useful examples, warnings and links; centered star CTA with 🤘 only. Light cover and separate dark Social preview require owner approval.
- GIT-FIRST: read actual baseline and index, exact scope, preserve owner changes, full diff and `git diff --check`. Remote READ_ONLY_FOR_AI: no commit, push, PR creation/merge, settings mutations, tags, releases, publication, gh, reset, restore, clean, stash, rebase, force or deletion without separate owner authorization. Owner uses signed commits and protected default branch.
