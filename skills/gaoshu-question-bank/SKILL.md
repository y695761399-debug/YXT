---
name: gaoshu-question-bank
description: 高职高专/专升本高等数学题库助手：从已有资料或 AI 生成题目，录入 Obsidian 高数题库（E:\AI\高数题库\高数），按章节/题型/难度检索筛选，组卷并导出 Word/PDF 试卷与参考答案。Use when the user mentions 高数题库、高等数学题库、高职高专高数、专升本高数、组卷、出卷、期中/期末数学试卷、录入数学题、生成数学题、数学试题。
---

# 高职高专/专升本 高等数学题库

## 题库位置与约定

- Obsidian 库根目录：`E:\AI\高数题库\高数`
- 优先使用 `vault_*` 工具读写；不可用时使用普通文件工具操作该目录。
- 题目目录：`01-题库/<章节>/<文件名>.md`，一章一文件夹；当前 8 个章节见 `01-题库/题库总览.md`。
- 试卷输出：`试卷/`（Word `.docx` + PDF `.pdf` + 参考答案）。
- 原始资料：`99-素材/`。
- 模板：`模板/题目模板.md`、`模板/试卷模板.md`。

## 题目格式（每题一个 Markdown）

```yaml
---
id: "例-极限-001"
title: "极限计算"
kind: "选择题"          # 选择题 / 填空题 / 计算题 / 证明题 / 应用题
chapter: "函数、极限与连续"
knowledge: [重要极限, 极限的计算]
difficulty: "易"       # 易 / 中 / 难
score: 5
source: "自编"        # 自编 / 资料名 / 年份真题
tags: [高数题库, 极限, 选择题]
---

## 题目
...

## 答案
...

## 解析
...
```

要求：

- `kind`、`chapter`、`knowledge`、`difficulty`、`score`、`source`、`tags` 必须填写，便于检索和按条件组卷。
- 一题一文件；题干、答案、解析分区写。选择题、填空题也要给解析或简要理由。
- 公式用 Unicode 与 `^` 记法（如 `x²`、`e^(2x)`、`∫₀¹`、`lim(x→0)`），保证在 Obsidian、Word、PDF 中都能正常显示。
- 避免与库中已有题目重复；生成后检查答案正确性、定义域与取值范围。
- 文件名规则：`<章节简称>-<年份或例>-<序号>.md`，如 `例-极限-001.md`。

## 工作流

### 1. 导入已有资料

1. 读取 `99-素材/` 中的 PDF、Word、图片或文本；OCR 后校对公式与符号。
2. 按章节拆分题目；给每题补上 `kind`、`knowledge`、`difficulty`、`score`、`source`、`tags`。
3. 用 `vault_create_note` 写入对应章节文件夹；如资料本身有答案，一并录入。
4. 更新 `01-题库/题库总览.md` 的统计（如需要）。

### 2. AI 生成题目

1. 先读 `01-题库/题库总览.md` 和 `references/知识点清单.md`，确认考纲、章节和已有题目。
2. 按用户给定的章节、题型、难度、题量出题；先列覆盖的知识点与题型配比，再逐题生成。
3. 每题独立验算；至少检查：题干完整、答案唯一/正确、选项无歧义、解析步骤正确。
4. 生成后写入对应章节，并避免与已有题目重复。

### 3. 检索与筛选

- 按章节：列出 `01-题库/<章节>/` 下的笔记。
- 按标签/属性：用 `vault_search_tags`、`vault_search`，或读 frontmatter 筛选 `kind`、`difficulty`、`knowledge`。
- 组卷前先列出候选题目清单，让用户确认或按用户要求自动选择。

### 4. 组卷与导出

1. 从题库选出题目，确定顺序、题型分区和分值；**总分与题量要加总核对**。
2. 把每题转换成试卷用的正文格式（`body`、`answer`、`solution`），写成组卷清单 JSON（结构见 `assets/example-manifest.json`），保存为 `试卷/<卷名>-配置.json`。
3. 运行脚本生成 Word：

```powershell
& 'C:\Users\Administrator\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' `
  'C:\Users\Administrator\.agents\skills\gaoshu-question-bank\scripts\make_paper.py' `
  --manifest 'E:\AI\高数题库\高数\试卷\<卷名>-配置.json' `
  --out 'E:\AI\高数题库\高数\试卷\<卷名>.docx' `
  --answers-out 'E:\AI\高数题库\高数\试卷\<卷名>-参考答案.docx'
```

4. 用 office 技能的 `document_convert` 把 `.docx` 转成 `.pdf`（输入 docx、format pdf），复制到 `试卷/`；没有转换工具时保留 docx 并告知用户。
5. 把卷名、题目 id、总分、覆盖知识点记录到回复中；可选在 `试卷/` 建一个 Markdown 记录页。

### 5. 质量检查清单

- [ ] 各题分值之和 = 总分
- [ ] 题目没有重复或超纲
- [ ] 每题有答案与解析
- [ ] 试卷与参考答案分文件
- [ ] 已生成/保存 `.docx` 与 `.pdf`

## 卷面默认设置

- 适用于高职高专、专升本高等数学；默认考试时间 90 分钟、满分 100 分。
- 题型顺序：选择题 → 填空题 → 计算题 → 应用题（可含证明题）。
- 难度配比建议：易 40% / 中 45% / 难 15%。
- 数学公式统一用 Unicode 与 `^` 记法，与题库保持一致。
