# ARCHITECTURE

## 模块边界

```text
notebooks/
  01_fetch_mca_levels_1_4.ipynb              # 权威四级抓取、合并、校验、导出
  02_fetch_mca_village_community_entities.ipynb # 可选村/社区实体抓取

data/
  raw/        # 原始响应缓存，默认不提交
  processed/  # 整理后的 CSV/JSON，默认不提交
  state/      # 断点、错误和运行状态，默认不提交

docs/
  FETCH_PLAN.md # 抓取范围、限速、验证与审批事项
```

## 数据流

1. MCA `xzqh/getList` → 原始树 JSON → 扁平行 → 校验 → 四级 CSV/JSON。
2. 四级县级清单 → MCA `stname/listPub` 分页 → 原始 JSONL → 村/社区实体 CSV。
3. 校验脚本读取输出和缓存，生成 `validation_report.json`。

## 代码模型

四级区划行核心字段：

- `code`：2/4/6/9 位层次码。
- `code12`：接口默认的 12 位右侧补零形式。
- `name/level/type/parent_code`。
- `province_code/prefecture_code/county_code/township_code`。
- `source/source_url/data_date/fetched_at`。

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
