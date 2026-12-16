# gaoshu-question-bank 使用说明（YXT 收录版）

- 来源：本机自建 skill（2026-12），非上游仓库。
- 本机安装位置：`C:\Users\Administrator\.agents\skills\gaoshu-question-bank\`（YXT 中为副本）。
- 配套 Obsidian 库：`E:\AI\高数题库\高数`（可跨机迁移，见根目录 `00-使用说明.md`）。

## 用途

面向高职高专 / 专升本高等数学教学的题库与组卷助手：

- 从已有资料（PDF/Word/图片/文本）或由 AI 生成题目；
- 按统一 YAML 格式录入 Obsidian 高数题库（8 个章节目录 + 模板 + 示例题）；
- 按章节、题型、难度、知识点筛选题目；
- 生成组卷清单 JSON，并导出 Word 试卷、参考答案与 PDF。

## 组成

- `SKILL.md`：完整工作流与约定（题库路径、题目格式、组卷与质检流程）。
- `references/知识点清单.md`：高职高专 / 专升提高等数学知识点索引与题型分值建议。
- `assets/example-manifest.json`：组卷清单 JSON 示例。
- `scripts/make_paper.py`：用 python-docx 从组卷 JSON 生成试卷与参考答案 `.docx`。

## 运行要求

- Python 3 + `python-docx`（本机用 DSH bundled Python 可运行：`C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`）。
- 生成 PDF 可用 DSH office 技能的 `document_convert`（docx → pdf）。

## 示例命令

```powershell
& 'C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' `
  'C:\Users\Administrator\.agents\skills\gaoshu-question-bank\scripts\make_paper.py' `
  --manifest 'E:\AI\高数题库\高数\试卷\示例-期中模拟卷-配置.json' `
  --out 'E:\AI\高数题库\高数\试卷\示例-期中模拟卷.docx' `
  --answers-out 'E:\AI\高数题库\高数\试卷\示例-期中模拟卷-参考答案.docx'
```
