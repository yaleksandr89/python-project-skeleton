# 参与贡献

## 选择语言

| Русский | English | Español | 中文 | Français | Deutsch |
| --- | --- | --- | --- | --- | --- |
| [Русский](https://github.com/yaleksandr89/python-project-skeleton/blob/master/.github/CONTRIBUTING.md) | [English](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/en/CONTRIBUTING.md) | [Español](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/es/CONTRIBUTING.md) | **中文** | [Français](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/fr/CONTRIBUTING.md) | [Deutsch](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/de/CONTRIBUTING.md) |

通过 [Issues](https://github.com/yaleksandr89/python-project-skeleton/issues) 报告错误；漏洞请遵循[安全策略](https://github.com/yaleksandr89/python-project-skeleton/security/policy)。

## 提交 PR 前

- 在实施前讨论重要的 API、兼容性、依赖和安全变更。
- 创建任务分支，使用带俄语描述的签名 Conventional Commits。
- 检查完整 diff，执行以下检查并报告真实结果和限制。
- 同步六种语言，只使用合成数据。
- 不要在公开 issue 中披露秘密或漏洞细节。

命令及编码要求见[开发](https://github.com/yaleksandr89/python-project-skeleton/blob/master/docs/langs/zh/development.md)。

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

在 PowerShell 后续命令中，用 `.\.venv\Scripts\python.exe` 替代 `python`。

```bash
git diff --check
```
