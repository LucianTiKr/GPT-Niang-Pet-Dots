---
name: import-gpt-niang-pet
description: 从本仓库原样安装柔线 Q 版 GPT 娘并启用为当前 Dot 的头像或 Codex 桌面宠物。用户提供本仓库链接并请求安装、启用或跨账号迁移时使用。
---

# 安装 GPT 娘

1. 用仓库中的 `pet-release.json` 和 `assets/gpt-niang-v2.png`。可克隆仓库，也可下载对应 GitHub Raw 文件；优先用固定提交或发布标签。从仓库根目录执行 `python skills/import-gpt-niang-pet/scripts/pet_tool.py verify assets/gpt-niang-v2.png`（Windows 可用 `py -3`）。这是 v2 定稿，不截帧、不改尺寸、不重画。
2. **当前 Dot**：在该账号查找已导入且能核对为同款的宠物；如有则复用。否则用当前可用的 Pets 工具处理这张已核验的 PNG：校验、准备上传、创建。用返回的新宠物 ID 设为当前 Dot 的头像，再从资料页读回新头像。不要切换桌面宠物。遇到同名但不能确认素材相同的记录，不覆盖；若当前对话没有可用的头像选择能力，告知用户剩余的一步。
3. **Codex 桌面**：优先使用原生宠物安装流程。对公开仓库，`python skills/import-gpt-niang-pet/scripts/pet_tool.py github-link <仓库链接>` 生成官方 v2 安装链接；在能打开桌面安装界面的环境使用它，或交给用户完成确认。也可从仓库根目录运行脚本的 `install`，本机刷新 Settings → Pets 后选择 GPT 娘。已获启用授权且有可用界面时直接选择并核对；若要用户点击，提供唯一剩余步骤。
4. 只报告已验证的状态：下载了、已导入、已成为头像或已启用桌面宠物。不要把两种目标混在一起。
