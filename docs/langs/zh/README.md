# Python Project Skeleton

[![Source](https://img.shields.io/badge/source-GitHub-blue?style=flat-square)](https://github.com/yaleksandr89/python-project-skeleton)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=flat-square)](https://www.python.org/)
[![CI](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml/badge.svg)](https://github.com/yaleksandr89/python-project-skeleton/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-brightgreen?style=flat-square)](../../../LICENSE)

![Python 项目模板封面](../../assets/python-project-skeleton-readme-cover.png)

## 选择语言

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](../../../README.md) | [English](../en/README.md) | [Español](../es/README.md) | **中文** | [Français](../fr/README.md) | [Deutsch](../de/README.md) |

独立 Python 项目的起始代码。应用类型和业务逻辑在开发时确定。

## 要求

Python 3.12 或更高版本及 Git。开发使用 Python 3.15。无外部运行时依赖。

## 快速开始

<!-- skeleton-only:start -->
从模板创建新项目？请参阅[分步指南](getting-started.md)。
<!-- skeleton-only:end -->

```bash
git clone https://github.com/yaleksandr89/python-project-skeleton.git
cd python-project-skeleton
```

创建并激活虚拟环境，然后安装开发工具。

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

在 PowerShell 后续命令中，用 `.\.venv\Scripts\python.exe` 替代 `python`。

## 示例 API

`repeat(value, count)` 函数将字符串重复 0 至 10 次，超出范围时抛出 `ValueError`。安装后，在项目根目录传入参数运行示例。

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

超出范围的错误（退出码 1）：

```text
Error: count must be between 0 and 10
```

未提供两个参数时输出 `Usage: repeat <value> <count>`；次数不是整数时输出 `Error: count must be an integer`。两种情况的退出码均为 1。

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

## 文档

- [开始使用](getting-started.md)
- [开发](development.md)
- [参与贡献](CONTRIBUTING.md)
- [安全策略](SECURITY.md)

## 反馈

- 可复现的错误: [GitHub Issues](https://github.com/yaleksandr89/python-project-skeleton/issues).
- 问题和想法: [GitHub Discussions](https://github.com/yaleksandr89/python-project-skeleton/discussions).

---

<p align="center">
  如果这个项目对您有帮助，请在 GitHub 上点亮星标，方便其他开发者找到它。🤘
</p>
