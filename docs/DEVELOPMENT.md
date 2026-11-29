# DEVELOPMENT

## 环境

- Windows 本机。
- Python 3.14.7 已检测到；Notebook 相关依赖尚未安装。
- 仓库级 Git 身份：`notebook <tiankongzhise@163.com>`。
- Git remote：`git@github-tk:tiankongzhise/china-division-codes.git`。

## 安装

在仓库根目录：

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

PowerShell 可使用：

```powershell
.venv\Scripts\Activate.ps1
```

## Notebook 检查

验证 notebook JSON 格式：

```bash
python -m json.tool notebooks/01_fetch_mca_levels_1_4.ipynb >/dev/null
python -m json.tool notebooks/02_fetch_mca_village_community_entities.ipynb >/dev/null
```

Windows cmd 不支持 `/dev/null` 时可直接运行 `python -m json.tool <file>` 并确认无异常。

## 运行方式

交互式：

```bash
jupyter notebook notebooks/
```

命令行执行（仅在批准全量抓取后）：

```bash
.venv/Scripts/python -m nbclient notebooks/01_fetch_mca_levels_1_4.ipynb
