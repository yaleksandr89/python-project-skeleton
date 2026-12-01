# 开始使用

<!-- skeleton-only:start -->
## 创建项目

下载主分支 ZIP 并解压到新目录，或使用 Use this template 创建仓库。不要使用 Fork。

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

## 初始化

在新副本的根目录执行。`--repo` 和 `--description` 为必选参数；`--owner`、`--display`、`--branch` 为可选参数。不带 `--apply` 时仅预览变更。

安装前使用 Python 3.12 或更高版本（必要时以 `python3` 替代 `python`）。初始化程序无需安装依赖。

```bash
python tools/initialize.py --help
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project."
python tools/initialize.py --owner=example-owner --repo=my-project --description="My Python project." --apply
```

交互模式：不带参数运行，仅在确认 `yes` 后写入。

```bash
python tools/initialize.py
```

> [!WARNING]
> 初始化后检查 diff。部分写入失败后不要重复运行。仅在派生项目中删除一次性文件。

```bash
git diff --check
git diff
```

## 删除模板专用文件

尚未提交时使用 Local-first 命令，已有提交时使用 GitHub-first 命令。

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

随后安装项目并执行检查。推送前核对远程仓库；更换所有者时检查署名和赞助信息。
删除模板专用文件后，按照“开发”中的说明创建虚拟环境并安装依赖。 [development.md](development.md)

```bash
git add -u
git diff --cached --check
git diff --cached
```

## 首次提交和推送

Local-first：在 GitHub 创建不含初始文件的空仓库。GitHub-first 已配置远程仓库；推送后创建合并到 master 的 PR。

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

[开发](development.md)

## GitHub 设置和首次 CI

GitHub Template Repository 复制文件，不复制设置、Secrets 或 Variables。首次推送前设置 General、Actions 和 Advanced Security；首次 CI 成功且检查名称已知后添加 Rulesets。设置可用性取决于可见性、套餐和权限。

设置保留 GitHub 界面的英文名称。Actions 中选择实际所有者；标签规则使用 Add target → Include by pattern → `v*`。

### General

| 设置 | 值 |
| --- | --- |
| Issues | ON |
| Discussions | ON |
| Sponsorships | ON (已配置赞助时) |
| Preserve this repository | ON |
| Enable release immutability | ON |
| Wikis | OFF |
| Projects | OFF |
| Allow merge commits | ON |
| Automatically delete head branches | ON |
| Allow squash merging | OFF |
| Allow rebase merging | OFF |
| Allow auto-merge | OFF |
| Template repository | ON (仅模板), OFF (派生项目) |
| Topics | 按项目设置 |
| Social preview | 按项目设置 |

### Actions → General

| 设置 | 值 |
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

| 设置 | Protect master | Protect release tags (使用时) |
| --- | --- | --- |
| Enforcement status | Active | Active |
| Bypass list | 空 | 空 |
| Target | 默认分支 | `v*` |
| Restrict creations | OFF | OFF |
| Restrict updates | OFF | ON |
| Restrict deletions | ON | ON |
| Block force pushes | ON | ON |
| Require signed commits | ON | — |
| Require a pull request before merging | ON | — |
| Required approvals (单一维护者) | 0 | — |
| Allowed merge methods | Merge | — |
| Require status checks to pass | 实际成功的检查 | — |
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

| 设置 | 值 |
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
| CodeQL analysis | 未配置 |
| Dependabot version updates | 未配置 |
| Check runs failure threshold | High or higher / Only errors |

使用 Actions → CI → Run workflow 手动运行。检查 PR 和 master CI。预期四项质量检查：两个 Python 版本、两个操作系统。不要将不存在的检查设为必需。不要为临时 smoke 项目创建标签或发布；真正发布需由所有者单独决定。
