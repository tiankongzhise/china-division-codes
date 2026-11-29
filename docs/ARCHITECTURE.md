# ARCHITECTURE

## 模块边界

```text
notebooks/
  01_fetch_mca_levels_1_4.ipynb              # 权威四级抓取、合并、校验、导出
  02_fetch_mca_village_community_entities.ipynb # 可选村/社区实体抓取

scripts/
  execute_notebook.py                         # 以仓库根目录为 kernel cwd 执行 Notebook

data/
  raw/        # 原始响应缓存，默认不提交
  processed/  # 整理后的 CSV/JSON，默认不提交
  state/      # 断点、错误和运行状态，默认不提交

docs/
  FETCH_PLAN.md # 抓取范围、限速、验证与审批事项
```

## 数据流

1. MCA `xzqh/getCodeList` canonical 表格分页 → 原始页 JSON → 规范化行 → 父级/谱系校验。
2. MCA `xzqh/getList` 原始树 JSON → 扁平行 → 仅用于 `type` 精确匹配补充和 `tree_only`/`table_only` 差异证据。
3. 校验与导出逻辑读取两类缓存，生成四级 CSV/JSON、差异 CSV 和 `validation_report.json`。
4. 四级县级清单 → MCA `stname/listPub` 分页 → 原始 JSONL → 村/社区实体 CSV（Plan B，未批准）。

## 代码模型

四级区划行核心字段：

- `code`：2/4/6/9 位层次码；台湾省保留官方占位值 `资料暂缺`。
- `code12`：民政部接口使用的 12 位右侧补零管理形式；它不是国家统计局含村级段的 12 位统计用区划代码。非数字占位行为空。
- `name/level/type/type_source/parent_code/parent_level/parent_name`。
- `province_code/prefecture_code/county_code/township_code`；地级直接下辖乡级时 `county_code` 为空。
- `source/source_url/source_table/source_page_num/data_date/fetched_at`。
- 正式行集由 canonical 表格决定；`type` 只来自 `getList` 的 `(level, code, name)` 精确匹配，无法匹配时为空，不从名称推断。

村/社区实体核心字段：

- `place_code_20`、`standard_name`、`place_type`、`place_type_code`。
- `township_code9`（来自 `area` 字段，需验证匹配）。
- `is_authoritative_admin_code=false`。
- `source/source_url/fetched_at`。

## 错误处理与恢复

- 网络错误、HTTP 429/5xx：指数退避重试。
- 父节点失败：记录失败并继续其他节点；最终报告阻断性 incomplete。
- 写入：临时文件 + 原子替换；JSONL 追加后立即 flush。
- 恢复：优先读取本地缓存，只有缺失或 `FORCE_REFRESH=True` 时重新请求。

## 安全与合规

- 不保存 token 或凭据；GitHub token 仅用于创建远端，不进入仓库。
- 不绕过访问控制，不抓取明确转为内部资料的国家统计局具体代码。
- 公开数据再分发前需确认许可与来源标注。

## 部署/运行

本地 Notebook 运行，无服务端部署。可使用 `nbclient` 进行命令行执行，但全量执行需用户批准。
