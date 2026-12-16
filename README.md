# YXT Skills

本仓库收录以下开源项目与自建 skill（小仓库完整复制，大仓库使用 Git 子模块引用）：

## MathModelAgent skills

- 来源：https://github.com/jihe520/MathModelAgent（commit `03f4eb388b3862b7bde55b508dceaf3d6b39d5ac`）
- 位置：`skills/`
- 内容：原样复制自 `MathModelAgent/skills/`，包含数学建模全流程 skills（`1start-mathmodel`、`2analysis-modeling`、`3coding-visual`、`4drawio`、`5writing`、`6verity`）以及 `doctor`、`typst-author`、`mathmodel-to-ei`、`mathmodel-figure-templates`、`_references` 和上游的 `skills.sh.json`。

## paper-orchestra

- 来源：https://github.com/google-research/paper-orchestra
- 位置：`paper-orchestra/`
- 内容：上游仓库内容原样保留，并在根目录新增 `SKILL.md` 作为 agent skill 入口，用于自动完成研究论文的大纲、文献综述、分节写作、润色和绘图流程。
- 许可：Apache-2.0（见 `paper-orchestra/LICENSE`）。

## guizang-ppt-skill

- 来源：https://github.com/y695761399-debug/guizang-ppt-skill（fork 自 op7418/guizang-ppt-skill，提交 `93d21bf4a73a851907a6eb00acbf30618236667a`）
- 位置：`skills/guizang-ppt-skill/`
- 内容：原样完整保留上游仓库文件，原有根目录 `SKILL.md` 未改动；新增 `USAGE.md` 记录来源和收录信息。

## LKY_OfficeTools

- 来源：https://github.com/y695761399-debug/LKY_OfficeTools（fork 自 OdysseusYuan/LKY_OfficeTools，提交 `6f9a1bd471918f3310e6be4a6d7f42d0d6e467cf`）
- 位置：`skills/LKY_OfficeTools/`
- 内容：完整保留上游仓库源码、资源、README 和 LICENSE；新增根目录 `SKILL.md` 作为 agent skill 入口。

## MathModel

- 来源：https://github.com/y695761399-debug/MathModel（fork 自 zhanwen/MathModel，分支 `master`）
- 位置：Git 子模块 `submodules/MathModel/`；skill 入口：`skills/MathModel/SKILL.md`
- 说明：上游仓库约 3.9 GB，未直接复制进 YXT。首次使用请执行 `git submodule update --init --depth 1 submodules/MathModel`。

## ppt-master

- 来源：https://github.com/y695761399-debug/ppt-master（fork 自 hugohe3/ppt-master，分支 `main`）
- 位置：Git 子模块 `submodules/ppt-master/`；skill 入口：`skills/ppt-master/SKILL.md`
- 说明：上游仓库约 77 MB、13,000+ 个文件，未直接复制进 YXT；完整工作流位于子模块 `skills/ppt-master/SKILL.md`。首次使用请执行 `git submodule update --init --depth 1 submodules/ppt-master`。

## dsh-tool-obsidian-vault

- 来源：https://github.com/Elervi/dsh-tool-obsidian-vault（提交 `0a4eac527aa59177a6c29b89a65e955f8ca19a59`）
- 位置：`skills/dsh-tool-obsidian-vault/`
- 内容：原样完整保留上游仓库文件（不含 `.git`）；新增 `USAGE.md` 记录来源和使用说明。为 DSH 提供 20 个 `vault_*` 工具，使 Agent 可读写本地 Obsidian 库。
- 许可：MIT（见目录内 `LICENSE`）。

## obsidian-dsh-dock

- 来源：https://github.com/Elervi/obsidian-dsh-dock（提交 `31a4ccdca66e2b79f184b7eca2fc3091410f4184`）
- 位置：`skills/obsidian-dsh-dock/`
- 内容：原样完整保留上游仓库文件（不含 `.git`）；新增 `USAGE.md` 记录来源和使用说明。Obsidian 插件，在右侧边栏内嵌 DSH Web UI，并向 Agent 注入当前 Obsidian 库路径。
- 许可：MIT（见目录内 `LICENSE`）。

## gaoshu-question-bank

- 来源：本机自建 skill（2026-12），非上游仓库。
- 位置：`skills/gaoshu-question-bank/`
- 内容：高职高专 / 专升本高等数学题库与组卷助手，含工作流 `SKILL.md`、知识点清单、组卷清单示例、`scripts/make_paper.py`（生成 Word 试卷与参考答案）。配套 Obsidian 高数题库位于本机 `E:\AI\高数题库\高数`。
