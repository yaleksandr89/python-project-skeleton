# 开发

## 环境配置

在虚拟环境中安装开发工具。CI 在 Linux 和 Windows 上检查 Python 3.12 和 3.15。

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

## 质量检查

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest
python -m pip check
```

PowerShell (Windows):

```powershell
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m pip check
```

使用类型标注、显式错误处理和标准库。替换示例时同步更新测试。不要提交密钥和生成文件。
