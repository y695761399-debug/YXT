# obsidian-dsh-dock 使用说明（YXT 收录版）

- 上游仓库：https://github.com/Elervi/obsidian-dsh-dock
- 收录提交：`31a4ccdca66e2b79f184b7eca2fc3091410f4184`
- 本目录完整保留原仓库文件（不含 `.git`）。

## 用途

Obsidian 社区插件：在 Obsidian 右侧边栏内嵌官方 DeepSeek Harness Web UI，并按库（per-vault）注入 `DSH_OBSIDIAN_VAULT_PATH`，把当前 Obsidian 库共享给 DSH Agent。已上架 Obsidian 插件市场（搜索 **DSH Dock**）。

## 安装

- 市场安装：Obsidian → 设置 → 第三方插件 → 浏览 → 搜索 **DSH Dock**。
- 手动安装：把 `main.js`、`manifest.json`、`styles.css` 复制到目标库的 `.obsidian/plugins/dsh-dock/`，重启 Obsidian 后在第三方插件中启用。

需要本机已安装 Obsidian 和 DSH。Agent 侧的 `vault_*` 工具由 [dsh-tool-obsidian-vault](../dsh-tool-obsidian-vault/) 提供。

