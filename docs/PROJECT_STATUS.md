# PROJECT_STATUS

## 当前阶段

Plan A（权威四级行政区划抓取）已完成 canonical 校正并通过本地验证；用户已接受该结果作为后续使用/发布基线（D-0008），并批准本次推送（D-0009）。当前进入第五级编制/发布来源调研。Plan B/C 未批准、未执行。数据尚未发布。

## 已完成

- 创建本地仓库：`E:\github\china-division-codes`。
- 创建 Public GitHub 远端：`tiankongzhise/china-division-codes`。
- 配置仓库级 Git 身份：`notebook <tiankongzhise@163.com>`。
- 使用 SSH remote：`git@github-tk:tiankongzhise/china-division-codes.git`。
- 完成民政部接口轻量探针和第五级编码来源调研。
- 编写抓取计划：见 `docs/FETCH_PLAN.md`。
- 初始化提交已推送到 `origin/main`；后续本地提交尚未推送。
- canonical 校正实现与文档已提交为本地提交 `0a5e6c2`（未推送）。
- 按 D-0005 完成 `getList` 四级树抓取：451/451 个目标成功，抓取失败数为 0。
- 按 D-0007 / CR-0001 完成 canonical 表格分页抓取：42/42 页成功，接口总数与收集行数均为 41,935。
- 生成 canonical 四级产物：`admin_levels_1_4_20251231.csv/json`、`tree_only_rows_20251231.csv`、`table_only_rows_20251231.csv`、`validation_report.json`；这些文件按 `.gitignore` 不提交。
- 新增 `scripts/execute_notebook.py`，确保命令行执行 Notebook 时以仓库根目录为 kernel cwd。

## 待批准

1. 是否需要导入 2023 历史统计用区划代码快照，以及可接受来源。
2. Public 仓库许可证选择。
3. 数据发布方式：本地生成、Git 提交压缩数据或 GitHub Release。
4. 是否执行 Plan B 村/社区地名实体补充抓取。

## 最近验证快照

- 2026-11-29：Notebook JSON 校验通过，全部 code cell 语法编译通过；`scripts/execute_notebook.py` 通过 `py_compile`。
- 2026-11-29：canonical normalization helper 测试通过，覆盖直辖市跳层、父级回填、谱系字段、类型精确补充和台湾省占位行。
- 2026-11-29：canonical 全量执行完成，`validation_report.json` 状态为 `pass`，错误列表为空。
- 2026-11-29：canonical 结果行数 41,935；层级计数为省级 34、地级 333、县级 2,845、乡级 38,723。
- 2026-11-29：结构计数为重复键 0、父级缺失 0、非法代码长度 0、非法 `code12` 0、乡级父级结构异常 0、父级层级异常 0、`parentName` 不一致 0。
- 2026-11-29：乡级父级结构包含 38,621 行县级下辖乡级和 102 行地级直接下辖乡级。
- 2026-11-29：独立复核通过：42 个 canonical 原始页状态均为 200、页码连续、总行数 41,935；CSV 键集与原始页规范化键集一致；嵌套 JSON 节点总数 41,935、根节点 34。
- 2026-11-29：`getList` 树与 canonical 表全量差异为 `tree_only_count=135`、`table_only_count=28`；差异行已单独导出，不进入正式 CSV/JSON。
- 2026-11-29：`type` 精确补充覆盖 41,907/41,935 行；缺失的 28 行正好等于 `table_only` 行，类型冲突数为 0。

## 当前风险

- 页面表格接口 `POST /xzqh/getCodeList` 是官方页面实测接口，不属于公开接口文档明确承诺的稳定契约；已保存每页请求参数和原始响应以便复核。
- `getList` 树包含 canonical 表没有的 135 行，且缺少 canonical 表中的 28 行；不能把 `getList` 树单独视为当前主表。
- 28 行 canonical 表新增/差异行没有 `type`；项目不从名称后缀推断类型。
- 台湾省为官方占位行 `资料暂缺`，没有数字 `code12`。
- 村/社区实体接口依赖页面实测行为，稳定性弱于文档接口；Plan B 未批准。
- Public 仓库尚未选择许可证。
- 后续本地提交尚未推送；push 需当次明确授权并完成署名/作者检查。
