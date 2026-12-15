---
name: mathmodel-resources
description: 数学建模竞赛资料库（MathModel）：历年研究生/本科生赛题、优秀论文、Word/LaTeX 论文模板、建模算法、Matlab 教程、思维导图与参考书目录。当用户要找数学建模赛题方向、论文范例、LaTeX/Word 模板或学习资料时使用；本 skill 提供检索与引用指引，不直接代替完整解题流程。
---

# MathModel 数学建模资料库

本 skill 是数学建模资料库 [MathModel](https://github.com/y695761399-debug/MathModel)（fork 自 [zhanwen/MathModel](https://github.com/zhanwen/MathModel)）的 DSH skill 入口。为了不在 YXT 仓库里重复存放约 3.9 GB 的资料，仓库通过 Git 子模块 `submodules/MathModel` 引用该资料库。

## 首次使用

在 YXT 仓库根目录初始化子模块：

```bash
git submodule update --init --depth 1 submodules/MathModel
```

资料位于 `submodules/MathModel/`，默认分支 `master`。仓库体积很大，建议只按目录浏览或从 GitHub 单独下载需要的文件，不要一次性把整个仓库内容读入上下文。

## 常见资源位置（子模块内）

- `README.md`：资料总目录以及每年赛题、论文、模板的导航
- `国赛试题/`、`国赛论文/`、`美赛论文/`
- `2021年数模悉知&论文模版/` 至 `2025年数模悉知&论文模版/`
- `数学建模Latex模版/`、`数学建模算法/`、`现代算法/`
- `数学建模技巧篇/`、`数学建模基础篇/`、`Matlab入门教程/`
- `教材及课件/`、`Mind/`、`高数学习资料/`
- 单文件：`数学建模应掌握的十类算法.md`、`比赛心得.md`、`选题、命题介绍分析.md`、`数学建模竞赛网上资源.md`

## 使用规范

1. 先读 `README.md` 定位年份和主题，再打开对应目录；不要递归遍历整个仓库。
2. 压缩包、视频、数据集等大附件通常只提供路径或链接，不要擅自解压、上传或复制到其他位置。
3. 引用论文、题目或模板时保留来源路径和链接；遵守原仓库的使用说明。
4. 如果用户要启动完整的数学建模流程，请配合 `skills/1start-mathmodel`、`skills/2analysis-modeling` 等 MathModelAgent skills 使用；本 skill 只负责资料定位与说明。
