# china-division-codes

用于获取、校验和整理中国行政区划代码的 Notebook 项目。

## 当前状态

- 本地仓库与 GitHub 远端已经建立。
- 已完成民政部接口轻量探针与第五级编码来源调研。
- **尚未执行全量抓取**；全量任务等待用户明确批准。
- 当前权威数据源截止日期：民政部国家地名信息库页面标注为 **2025-12-31**。

## 核心结论

1. 民政部《行政区划代码管理办法》（民政部令第 79 号）规范的行政区划建制为省、地、县、乡四级；国家地名信息库当前也明确只发布这四级代码。
2. 村委会、居委会是基层群众性自治组织，不是一级行政区划建制；通常所谓“第五级行政区划代码”实际是国家统计局的**统计用区划代码**村级段。
3. 国家统计局自 2024 年 10 月起不再公开具体统计用区划代码和城乡划分代码，因此当前没有公开可抓取的权威村级 12 位统计用区划代码整表。
4. 国家地名信息库可抓取村/社区地名实体（行政村 `21610`、社区 `21620`），但返回的是 **20 位标准地名代码**，不能冒充权威 12 位村级统计用区划代码。

## 计划产物

- `data/processed/admin_levels_1_4_20251231.csv`：权威四级行政区划扁平表。
- `data/processed/admin_levels_1_4_20251231.json`：权威四级嵌套树。
- `data/processed/village_community_entities_mca.csv`：村/社区地名实体表（可选、非权威行政区划代码）。
- `data/processed/validation_report.json`：抓取完整性与一致性报告。

`data/` 下的抓取结果默认不入库提交；后续可通过 GitHub Release 或压缩产物发布。

## 使用方式

```bash
python -m venv .venv
.venv/Scripts/activate  # Windows PowerShell 使用 .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook notebooks/
```

Notebook：

- `notebooks/01_fetch_mca_levels_1_4.ipynb`：民政部权威四级行政区划抓取。
- `notebooks/02_fetch_mca_village_community_entities.ipynb`：村/社区地名实体抓取（可选，非权威第五级代码）。

详细抓取计划见 [docs/FETCH_PLAN.md](docs/FETCH_PLAN.md)。
