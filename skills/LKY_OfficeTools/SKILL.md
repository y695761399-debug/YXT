---
name: lky-office-tools
description: LKY_OfficeTools 是一键下载、安装、激活 Microsoft Office 的 Windows 小工具。当用户要在 Windows 上安装或激活 Office、或询问 LKY_OfficeTools 的用法时使用；该工具会安装/修改系统 Office，运行时需要用户明确同意。
---

# LKY_OfficeTools（Windows Office 安装/激活工具）

本目录完整收录 [LKY_OfficeTools](https://github.com/y695761399-debug/LKY_OfficeTools)（fork 自 [OdysseusYuan/LKY_OfficeTools](https://github.com/OdysseusYuan/LKY_OfficeTools)）的源码和文档。它是一个 Windows 桌面工具，不是纯脚本库；源码为 C#（`LKY_OfficeTools.sln` / `LKY_OfficeTools/LKY_OfficeTools.csproj`）。

## 何时使用

- 用户在 Windows 上要求安装、重新安装、清理或激活 Microsoft Office。
- 用户询问 LKY_OfficeTools 的功能、用法或运行环境。

## 运行前确认

1. 需要 Windows 10 (1703) 或更高版本，并具备管理员权限。
2. 运行前请用户关闭所有 Office 程序，并确认是否接受安装/激活操作及其对系统现有 Office 架构的影响。
3. 需要联网下载 Office 安装包及所需组件。
4. 建议先阅读本目录的 `README.md`；许可证和使用说明见 `LICENSE.txt`。

## 推荐运行方式

上游推荐直接使用发布包：

1. 下载形如 `LKY_OfficeTools_v*.zip` 的发布压缩包（优先使用用户 fork 的 Releases；没有时再参考上游 Releases）。
2. 解压后运行 `LKY_OfficeTools.exe`。
3. 按程序提示选择要安装的组件（Word、PowerPoint、Excel 以及其他 Office 组件），并确认是否卸载其他架构版本。

如果需要从源码构建，可使用 Visual Studio 打开 `LKY_OfficeTools.sln`，或按项目说明使用 .NET Framework 工具链构建。

## 注意事项

- 该工具会自动部署并激活 Office；仅在用户明确要求时执行，不要静默运行。
- 遵守上游 README 的版权与使用说明，不要修改或删除 `LICENSE.txt` 等许可信息。
- 除非用户授权，不要修改系统 Office 配置、注册表或执行清理操作。
- 若下载、安装或激活失败，保留程序输出的错误信息并告知用户，不要自行反复重试或绕过失败。
