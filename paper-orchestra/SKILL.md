---
name: paper-orchestra
description: "Automated AI research paper writing with PaperOrchestra multi-agent pipeline. Use when turning research ideas and experimental logs into a submission-ready LaTeX manuscript and PDF, including outline generation, literature review, section writing, content refinement, and plotting."
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob
---

# PaperOrchestra 论文写作流程

本 skill 封装 Google Research 的 [paper-orchestra](https://github.com/google-research/paper-orchestra) 多智能体论文写作框架。原仓库代码未修改，本目录新增此 `SKILL.md` 作为 agent 调用入口。

## 何时使用

- 用户有研究想法、实验记录（以及可选的结果图），希望生成可投稿的 LaTeX 论文和 PDF。
- 需要自动完成大纲、文献综述、分节撰写、内容润色、图表生成等步骤。
- 输入需要遵循 `--raw_materials_dir` 目录结构，其中至少包含想法文件和实验日志。

## 运行环境

- Python 3.11（上游 README 推荐）。
- 安装依赖（在本 skill 目录下执行）：
  ```bash
  python -m pip install -r requirements.txt
  ```
- 准备模型 API 密钥（通过环境变量或 `.env` 文件，不要把真实密钥提交到仓库）：
  - `GEMINI_API_KEY`，或 `VERTEX_AI_PROJECT` + `VERTEX_AI_LOCATION`
  - `OPENAI_API_KEY`（使用 OpenAI 模型时）
  - `SEMANTIC_SCHOLAR_API_KEY`（可选，用于文献检索）
- 上游模板默认自带 `templates/cvpr2025/` 和 `templates/iclr2025/`；也可以使用自己的 LaTeX 模板目录。

## 输入约定

`--raw_materials_dir` 指向一个素材目录，通常包含：

- 想法文件：默认 `idea_sparse.md`（可用 `--idea_filename` 修改）
- 实验日志：默认 `experimental_log.md`（可用 `--experimental_log_filename` 修改）
- 若关闭 plotting（`--use_plotting false`），建议提供 `figures/` 目录，放入论文所需的 `.pdf`、`.png` 或 `.jpg` 图片

`--latex_template_dir` 指向 LaTeX 模板目录，例如本 skill 下的 `templates/cvpr2025`。

## 执行

在本 skill 目录运行：

```bash
python paper_writing_cli.py \
  --raw_materials_dir /path/to/raw_materials \
  --latex_template_dir ./templates/cvpr2025 \
  --output_dir /path/to/output \
  --use_plotting false
```

常用参数：

- `--use_plotting true`：启用绘图智能体，根据代码生成图；需要相应模型可用
- `--writer_model_name` / `--reflection_model_name` / `--plotting_model_name`：覆盖默认模型（默认 `gemini-3.1-pro-preview`）
- `--research_cutoff YYYY-MM`：文献检索截止年月
- `--output_dir` 不填时会创建带时间戳的 `paper_output_<时间>` 目录

## 流程与验收

1. 检查输入素材和模板目录，向用户确认输出目录、模板和是否启用绘图。
2. 安装依赖、配置 API 密钥后运行 CLI。
3. 检查输出目录中的关键产物：`final_paper.pdf`、`latex_writeup/`（含生成的 LaTeX 源码）、`outline.json`、`literature_agent_output/` 和 `content_refinement_workdir/`。
4. 若论文 PDF 未生成，保留错误信息并检查日志、LaTeX 编译环境和模型密钥；不要在缺少密钥或输入时声称已生成。
5. 将最终 PDF 路径和主要产物报告给用户。

## 上游来源与许可

- 仓库：https://github.com/google-research/paper-orchestra
- 许可证：Apache-2.0（见本目录 `LICENSE`）
