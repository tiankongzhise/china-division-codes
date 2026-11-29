# DEVELOPMENT

## 环境

- Windows 本机。
- Python 3.14.7 已检测到；仓库 `.venv` 已安装 Notebook 执行依赖。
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

命令行执行（仅在批准全量抓取后；示例使用仓库副本，避免把执行输出写回源 Notebook）：

```bash
PYTHONUTF8=1 RATE_LIMIT_SECONDS=1.0 RUN_FULL_CRAWL=true RUN_SMOKE_TEST=false \
  .venv/Scripts/python scripts/execute_notebook.py \
  notebooks/01_fetch_mca_levels_1_4.ipynb \
  data/state/01_fetch_mca_levels_1_4.executed.ipynb
```

`scripts/execute_notebook.py` 显式把仓库根目录设为 kernel cwd，避免 Notebook 所在目录改变 `data/` 输出位置。

`RUN_FULL_CRAWL` 默认为 `False`；不要在未获批准时设置 `true`。`FORCE_REFRESH=true` 会忽略已有缓存重新请求，需单独谨慎使用。
