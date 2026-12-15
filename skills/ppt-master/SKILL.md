---
name: ppt-master
description: 使用 PPT Master 工作流生成、重建、编辑、套用模板和美化原生可编辑 PowerPoint（PPTX），支持从文档、主题或页面视觉重建演示文稿以及添加动画、旁白等内容。当用户要制作、修改、美化或增强 PPT/PPTX 演示文稿，或明确提到 ppt-master 时使用。
---

# PPT Master 入口

本目录是 YXT 仓库中的 skill 入口。完整、权威的工作流位于子模块：

`../../submodules/ppt-master/skills/ppt-master/SKILL.md`

## 首次使用

在 YXT 仓库根目录初始化子模块：

```bash
git submodule update --init --depth 1 submodules/ppt-master
```

初始化后，读取 `../../submodules/ppt-master/skills/ppt-master/SKILL.md`，并严格按该文件及其路由文档执行（包括它要求的脚本完整性检查和路由选择）。

## 来源与版本

- 用户 fork：https://github.com/y695761399-debug/ppt-master
- 上游仓库：https://github.com/hugohe3/ppt-master
- 子模块内 skill 版本：6.11.0
- 许可：MIT（见子模块根目录 `LICENSE`）

## 使用约束

- 本入口只转发上游工作流，不重写其步骤；请始终以子模块中的 `skills/ppt-master/SKILL.md` 为准。
- 该仓库约 77 MB、13,000+ 个文件，因此使用 Git 子模块引用，而不是完整复制进 YXT。
- 本地数据、API 密钥和生成文件不要提交到 YXT 仓库。
