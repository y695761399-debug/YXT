# dsh-tool-obsidian-vault 使用说明（YXT 收录版）

- 上游仓库：https://github.com/Elervi/dsh-tool-obsidian-vault
- 收录提交：`0a4eac527aa59177a6c29b89a65e955f8ca19a59`
- 本目录完整保留原仓库文件（不含 `.git`）。

## 用途

给 DeepSeek Harness（DSH）提供 20 个 `vault_*` 工具，让 Agent 直接搜索、读写本地 Obsidian 库笔记，支持反向链接、frontmatter、标签、安全重命名、回收站删除等。配合 [obsidian-dsh-dock](../obsidian-dsh-dock/) 使用时，可优先通过 Obsidian 官方 API（metadataCache / fileManager）读写，UI 与索引即时刷新。

## 安装

按上游 README 的方式作为 DSH profile bundle 安装后重启 DSH，新建会话并选择「Obsidian 模式」预设。注意：上游 0.7.3 的 `peerDependencies` 面向 DSH 0.1.1-rc.2；在 DSH 0.3.0 上需要做版本兼容与旧版 preset 迁移。

## 本机 DSH 0.3.0 兼容安装（2026-12）

本机已在 DSH 0.3.0-rc.2 上启用（profile `desktop`）：把本目录复制到本地 `installed-bundles/dsh-tool-obsidian-vault`，做了三处兼容修改后以本地 bundle 安装：

1. `package.json` 中 `@deepseek-ai/dsh-tools`、`@deepseek-ai/dsh-llm` 的 peerDependency 改为 `^0.3.0-rc.2`。
2. `cordis.patch.yml` 改为 `installPreset: false`、`registerTools: true`（0.3.0 不再读取旧版 `~/.dsh/.agent-presets/`）。
3. `lib/tools.js` 的所有 `ctx.fs.writeText/editText` 写调用追加第 5 个参数 `sandboxPolicyFor(ctx, exec)`（取 `ctx.get('sandboxPolicy').resolve({session})`），否则写操作在 sandboxed fs 下报 `FS_SANDBOX_DENIED`。

安装后无需新建「Obsidian 模式」预设，20 个 `vault_*` 工具直接在本会话可用。`vault_list_vaults` 未发现已注册 Obsidian 库时回退到会话工作目录；也可显式传 `vault` 参数指定任意目录。
