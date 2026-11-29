# AGENTS.md

> ⚠️ **AI 署名约定**（AI Signature Policy）：本地初始提交未检出 AI 署名；后续如出现署名需求，每次单独询问。
> 记录于 2026-11-29，触发场景：首次 push origin main，检出 0 条署名。
> 约定：每次单独询问
> 修改约定请直接编辑本行。
>
> ⚠️ **贡献者身份约定**（Author Identity Policy）：本地提交使用用户指定身份；发现其他作者身份时暂停并询问。
> 记录于 2026-11-29，触发场景：首次 push origin main，检出 0 个名单外作者。
> 约定：每次单独询问
> 允许身份：notebook <tiankongzhise@163.com>
> 修改约定请直接编辑本行。

本文件只保存稳定约束、必读入口和文档地图。当前阶段、验证结果、批准状态和未决事项统一读写 [PROJECT_STATUS](docs/PROJECT_STATUS.md)。

## 每次任务开始时的最低阅读

1. 先读 [PROJECT_STATUS](docs/PROJECT_STATUS.md)。
2. 再按任务类型读文档地图中的专门文档。
3. 文件存在、自评通过、用户沉默、超时或“看起来合理”都不是用户批准。
4. 只读审查和局部维护不重启项目发现；影响已批准基线时先走变更控制。

## 项目事实

- 目标：获取、校验和整理中国行政区划代码，并澄清“第五级”代码口径。
- 类型：无 UI、无服务端数据库的数据抓取/整理项目。
- 技术形态：Python + Jupyter Notebook，优先标准库。
- 主要产物：Notebook、CSV/JSON 数据文件、验证报告和来源说明。
- 非目标：不生成或冒充当前权威村级 12 位统计用区划代码，不构建在线 API。
- 许可证/分发形态：Public 仓库；许可证待用户决定，见 [DECISIONS](docs/DECISIONS.md)。
- 关键目录：`notebooks/`、`docs/`、`data/raw/`、`data/processed/`、`data/state/`。

## 文档地图

| 目的/任务 | 先读 | 修改后记录到哪里 |
|---|---|---|
| 当前状态、验证结果、未决事项 | [PROJECT_STATUS](docs/PROJECT_STATUS.md) | [PROJECT_STATUS](docs/PROJECT_STATUS.md) |
| 抓取范围、接口事实、限速、审批事项 | [FETCH_PLAN](docs/FETCH_PLAN.md) | 抓取政策变化时更新；批准证据写 [DECISIONS](docs/DECISIONS.md) |
| 项目目标、范围、验收标准 | [PRD](docs/PRD.md) | 批准后实质变化先建 `docs/changes/CR-<id>.md` |
| 调研证据、初始化事实 | [PROJECT_DISCOVERY](docs/PROJECT_DISCOVERY.md) | 新证据写入该文件；形成选择后同步 [DECISIONS](docs/DECISIONS.md) |
| 村级段/“第五级”统计用区划代码编制与发布调研 | [LEVEL5_STATISTICAL_CODE_RESEARCH](docs/LEVEL5_STATISTICAL_CODE_RESEARCH.md) | 新增证据、地方公开实例或结论变化时更新 |
| 架构、模块边界、数据字段 | [ARCHITECTURE](docs/ARCHITECTURE.md) | 结构或字段变化时更新 |
| 开发命令、环境、维护流程 | [DEVELOPMENT](docs/DEVELOPMENT.md) | 命令或流程变化时更新，验证快照写 PROJECT_STATUS |
| 测试策略与验收设计 | [TEST_PLAN](docs/TEST_PLAN.md) | 测试策略变化时更新，实际结果写 PROJECT_STATUS |
| 决策、批准证据、替代方案 | [DECISIONS](docs/DECISIONS.md) | 新决策或批准立即更新 |
| AI 署名、作者身份、push/merge 权限、远端传输与凭据边界 | [GIT_GOVERNANCE](docs/GIT_GOVERNANCE.md) | 政策和证据变化时更新 |
| commit message 规范 | [COMMIT_MESSAGES](docs/COMMIT_MESSAGES.md) | 规范变化时更新 |
| 信息权威来源 | [INFORMATION_AUTHORITY](docs/INFORMATION_AUTHORITY.md) | 新增事实类型或权威位置变化时更新 |

<!-- CONSTRAINTS:BEGIN -->
## 核心不变量

1. `AGENTS.md` 是入口和稳定规则，不是项目日记、状态板或完整开发手册。
2. 一条事实只有一个权威来源；其他文档引用，不重复维护。
3. 不虚构批准、验证结果、运行时角色、CI 状态或命令。
4. 不提交 token、密钥、凭据、真实私有配置或本机隐私路径。
5. 不擅自 push、merge、发布、改写历史或清理分支；这些操作按当次明确授权执行。
6. 未获用户批准前，不执行全量抓取；轻量探针只能用于验证接口行为。
7. 默认单线程、限速抓取，使用指数退避、断点续跑、原子写文件；不绕过验证码、访问控制或反爬机制。
8. 不得把国家地名信息库的 20 位标准地名代码称为“权威第五级行政区划代码”。
9. 不得把非官方镜像、推导编码或历史统计用区划代码标注为当前权威数据。
10. 民政部四级行政区划数据、国家统计局统计用区划代码和国家地名信息库地名实体必须分表、分字段、分来源说明。

## Git 与提交约束

- 默认分支：`main`。
- 提交语言：摘要和正文默认中文，type 前缀英文机器可读。
- commit message 必须符合 [COMMIT_MESSAGES](docs/COMMIT_MESSAGES.md)；不得写 `update`、`fix`、`misc` 等无信息量摘要。
- 提交前检查工作区、diff、staged diff、作者身份、AI 署名和敏感信息。
- 仓库级身份为 `notebook <tiankongzhise@163.com>`；不得静默继承或改用其他身份。
- Git clone/fetch/pull/push 默认使用 SSH；无明确例外不得使用 HTTP(S) Git remote。
- 约束区内的任何变更都必须被用户明确点名、已批准提案或对应 D/CR 记录覆盖；“修正”“按规范处理”“继续”等模糊指令不构成约束变更授权。
<!-- CONSTRAINTS:END -->

## 编码与验证

- 格式化、依赖、Notebook 执行和检查命令见 [DEVELOPMENT](docs/DEVELOPMENT.md)。
- 测试策略见 [TEST_PLAN](docs/TEST_PLAN.md)。
- 未运行不宣称通过；验证快照写 [PROJECT_STATUS](docs/PROJECT_STATUS.md)。
- 大体积抓取产物默认不提交 Git；发布方式需按 [DECISIONS](docs/DECISIONS.md) 另行批准。

## 变更控制

对已批准抓取范围、数据口径、字段结构、发布方式、Git 治理或许可证的实质变化，先建立 `docs/changes/CR-<id>.md`；用户明确授权的当次变更可作为批准证据。仅创建 CR 不等于批准。

## Definition of Done 与审核包

每次完成输出一页以内 Review Packet：完成内容和产物入口、验证与置信度、至多三项待决定、风险/未完成事项、当前审核门与下一步。审核门处暂停，不自行进入下一阶段。
