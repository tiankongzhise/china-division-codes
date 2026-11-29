# GIT_GOVERNANCE

## 作者身份

仓库本地配置：

- `user.name=notebook`
- `user.email=tiankongzhise@163.com`

该身份由用户在本项目初始化时明确指定。发现其他作者身份时，暂停并询问，不静默改写历史。

## AI 署名

项目固定约定为“每次单独询问”，权威摘要见 `AGENTS.md` 顶部 AI Signature Policy。当前初始提交未检出 AI 署名。

## 远端传输

- Git clone/fetch/pull/push 默认使用 SSH。
- 当前 remote：`origin git@github-tk:tiankongzhise/china-division-codes.git`。
- `github-tk` 是本机 OpenSSH config 中已验证可认证到 `tiankongzhise` 的 alias；不记录私钥路径或内容。
- 不得静默 fallback 到 HTTP(S) Git remote。
- token + HTTPS 只可用于已获授权的 GitHub API 操作，例如创建远端仓库；token 不得写入 remote URL、文档、日志或提交。

## push/merge/发布权限

- push、merge、release 需要当次明确授权。
- 本项目初始化阶段用户已授权“创建远端”；这不自动授权后续全量数据抓取或数据发布。
- 不改写历史、不强推、不删除分支，除非用户对该具体操作明确批准。

## 提交前检查

1. `git status`、工作区 diff、staged diff。
2. 作者身份是否符合本文件。
3. 是否包含 token、密钥、凭据或本机隐私路径。
4. commit message 是否符合 `docs/COMMIT_MESSAGES.md`。
