# china-division-codes

用于获取、校验和整理中国行政区划代码的 Notebook 项目。

## 当前状态

- Plan A（民政部省、地、县、乡四级）已完成 canonical 校正抓取；数据截止日期为 **2025-12-31**。
- 正式行集以民政部行政区划代码页面表格 `Xzqh20251231` 为准；`getList` 树接口只用于补充类型字段并保留差异证据。
- 最新验证通过：41,935 行，其中省级 34、地级 333、县级 2,845、乡级 38,723；重复键、父级缺失、非法代码长度均为 0。
- Plan B（村/社区地名实体）和 Plan C（历史统计代码快照）尚未批准、未执行。
- 抓取产物默认不提交 Git；当前本地生成文件位于 `data/processed/`。

## 核心结论

1. 民政部《行政区划代码管理办法》（民政部令第 79 号）规范的行政区划建制为省、地、县、乡四级；国家地名信息库当前也明确只发布这四级代码。
2. 村委会、居委会是基层群众性自治组织，不是一级行政区划建制；通常所谓“第五级行政区划代码”实际是国家统计局的**统计用区划代码**村级段。
3. 国家统计局自 2024 年 10 月起不再公开具体统计用区划代码和城乡划分代码，因此当前没有公开可抓取的权威村级 12 位统计用区划代码整表。
4. 国家地名信息库可抓取村/社区地名实体（行政村 `21610`、社区 `21620`），但返回的是 **20 位标准地名代码**，不能冒充权威 12 位村级统计用区划代码。

## 主要产物

- `data/processed/admin_levels_1_4_20251231.csv`：canonical 四级行政区划扁平表。
- `data/processed/admin_levels_1_4_20251231.json`：canonical 四级嵌套树。
- `data/processed/tree_only_rows_20251231.csv`：`getList` 树存在但 canonical 表不存在的差异证据行，不是当前有效区划。
- `data/processed/table_only_rows_20251231.csv`：canonical 表存在但 `getList` 树不存在的差异证据行。
- `data/processed/validation_report.json`：完整性、一致性、差异和类型覆盖率报告。

注意：`code12` 只是民政部接口的 12 位右侧补零管理形式，不是国家统计局含村级段的 12 位统计用区划代码。台湾省行保留官方占位值 `资料暂缺`，没有数字 `code12`；28 行 canonical 表新增/差异行无法从 `getList` 精确补充 `type`，项目不从名称后缀推断类型。

## 使用方式

```bash
python -m venv .venv
.venv/Scripts/activate  # Windows PowerShell 使用 .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook notebooks/
```

Notebook：

- `notebooks/01_fetch_mca_levels_1_4.ipynb`：民政部四级行政区划 canonical 抓取、校验与导出。
- `notebooks/02_fetch_mca_village_community_entities.ipynb`：村/社区地名实体抓取（Plan B，未批准，非权威第五级代码）。

详细抓取计划、接口边界和批准状态见 [docs/FETCH_PLAN.md](docs/FETCH_PLAN.md) 与 [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md)。
