# PROJECT_STATUS

## 当前阶段

抓取计划与项目骨架已建立，等待用户批准执行范围。

## 已完成

- 创建本地仓库：`E:\github\china-division-codes`。
- 创建 Public GitHub 远端：`tiankongzhise/china-division-codes`。
- 配置仓库级 Git 身份：`notebook <tiankongzhise@163.com>`。
- 使用 SSH remote：`git@github-tk:tiankongzhise/china-division-codes.git`。
- 完成民政部接口轻量探针和第五级编码来源调研。
- 编写抓取计划：见 `docs/FETCH_PLAN.md`。
- 创建本地初始提交 `b151e6d`（尚未推送）。

## 待批准

1. 是否执行 Plan A：权威四级行政区划抓取。
2. 是否执行 Plan B：村/社区地名实体抓取。
3. 是否接受默认单线程 `0.5s/请求` 限速。
4. 是否需要导入 2023 历史统计用区划代码快照，以及可接受来源。
5. Public 仓库许可证选择。

## 最近验证快照

- 2026-11-29：轻量探针确认 `GET /9095/xzqh/getList` 可返回省地县乡树片段。
- 2026-11-29：轻量探针确认 `POST /9095/stname/listPub` 空关键词可按类型分页返回行政村/社区实体。
- Notebook JSON 与全部 code cell 语法编译检查已通过（未执行网络抓取单元格）。
- 四级树扁平化样例测试通过；Markdown 本地链接检查通过；秘密模式扫描未发现命中。
- 2026-11-29：根树轻量探针计数为省级 34、地级 333、县级 2847；全量乡级抓取目标预计为 333 个地级节点 + 118 个省级直辖县级节点。
- 全量抓取尚未执行。

## 当前风险

- 村/社区实体接口依赖页面实测行为，稳定性弱于文档接口。
- Public 仓库尚未选择许可证。
- 远程仓库刚创建且当前为空；本地初始提交是否推送需用户明确授权。
