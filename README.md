# GPT 娘 · 柔线 Q 版

一只白发紫瞳的小龙娘，可以设为 Dot 的动态头像，也可以安装成 Codex 桌面宠物。

仓库包含完整的 v2 动画素材、安装脚本和安装 skill。动画有九组动作和十六个视线方向。

## 安装到 Dot

把下面这段话复制给你的 Dot：

> 请把这个仓库里的 GPT 娘设为你的动态头像：https://github.com/LucianTiKr/GPT-Niang-Pet-Dots 。请读取仓库的安装说明，使用 assets/gpt-niang-v2.png 导入 Pets，并应用为当前头像。

安装完成后，可以在 Dot 的个人资料和聊天界面查看头像。

也可以直接下载仓库中的 `assets/gpt-niang-v2.png`，把文件发给 Dot，再发送：

> 请将这张动画图导入 Pets，并设为你当前的动态头像。

## 安装到 Codex 桌面端

把下面这段话复制给 Codex：

> 请帮我安装并启用这个仓库里的 GPT 娘桌面宠物：https://github.com/LucianTiKr/GPT-Niang-Pet-Dots 。请按仓库说明使用现有动画素材完成安装；如果需要我在客户端确认，请打开对应的安装界面。

也可以按照下面的步骤手动安装。

### 1. 下载项目

在仓库页面点击 **Code → Download ZIP**，下载后解压。

如果使用 Git，运行：

```sh
git clone https://github.com/LucianTiKr/GPT-Niang-Pet-Dots.git
cd GPT-Niang-Pet-Dots
```

### 2. 运行安装脚本

在项目根目录打开终端，运行：

```sh
python skills/import-gpt-niang-pet/scripts/pet_tool.py install
```

Windows 上也可以使用：

```powershell
py -3 skills/import-gpt-niang-pet/scripts/pet_tool.py install
```

脚本会校验动画文件，并将 GPT 娘安装到本机 Codex 的宠物目录。

### 3. 选择 GPT 娘

打开 Codex 的 **Settings → Pets**，刷新宠物列表，选择 **GPT 娘**。

Dot 使用的是聊天中的动态头像，Codex 使用的是桌面宠物，显示尺寸会随客户端而有所不同。

## 生成桌面安装链接

下载项目后，在项目根目录运行：

```sh
python skills/import-gpt-niang-pet/scripts/pet_tool.py github-link https://github.com/LucianTiKr/GPT-Niang-Pet-Dots
```

脚本会输出一个 `codex://pets/install` 链接。打开链接后，按客户端提示安装。

链接格式见[官方文档](https://learn.chatgpt.com/docs/app/commands#pets)。

## 仓库文件

- `assets/gpt-niang-v2.png`：GPT 娘 v2 动画图。
- `pet-release.json`：素材信息、尺寸和 SHA-256 校验值。
- `skills/import-gpt-niang-pet/`：供智能体读取的安装 skill，包含说明和脚本。
- `AGENTS.md`：仓库安装指引。
- `NOTICE.md`：角色参考与素材来源说明。

## 素材来源

角色参考 [T7moris/GPT-Niang](https://github.com/T7moris/GPT-Niang)，素材来源与使用说明见 [NOTICE.md](NOTICE.md)。
