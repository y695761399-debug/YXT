# dsh-tool-obsidian-vault 使用说明（YXT 收录版）

- 上游仓库：https://github.com/Elervi/dsh-tool-obsidian-vault
- 收录提交：`0a4eac527aa59177a6c29b89a65e955f8ca19a59`
- 本目录完整保留原仓库文件（不含 `.git`）。

## 用途

给 DeepSeek Harness（DSH）提供 20 个 `vault_*` 工具，让 Agent 直接搜索、读写本地 Obsidian 库笔记，支持反向链接、frontmatter、标签、安全重命名、回收站删除等。配合 [obsidian-dsh-dock](../obsidian-dsh-dock/) 使用时，可优先通过 Obsidian 官方 API（metadataCache / fileManager）读写，UI 与索引即时刷新。

## 安装

按上游 README 的方式作为 DSH profile bundle 安装后重启 DSH，新建会话并选择「Obsidian 模式」预设。注意：上游 0.7.3 的 `peerDependencies` 面向 DSH 0.1.1-rc.2；在 DSH 0.3.0 上需要做版本兼容与旧版 preset 迁移。
