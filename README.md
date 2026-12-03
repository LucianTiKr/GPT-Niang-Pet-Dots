# GPT 娘 · 柔线 Q 版

把这只白发紫瞳的小龙娘装到 Dot 或 Codex。仓库带着定稿动画：换电脑、换账号，用的还是同一套图和动作。

## 发一句就能装

把下面的「仓库链接」换成当前 GitHub 仓库的网址，然后发给你的 **Dot**：

> 请从这个 GitHub 仓库安装 GPT 娘到你自己身上，让她成为你现在的头像：仓库链接。请用仓库里的定稿动画，下载并校验后原样导入，最后确认头像已经换好。

要装到 **Codex 桌面端**，把这句发给 Codex：

> 请从这个 GitHub 仓库把 GPT 娘装成我这台电脑上的 Codex 桌面宠物：仓库链接。请使用定稿动画并直接启用；如果客户端需要我确认，直接打开安装界面。

## 装完是什么样？

和这套定稿一样：同一张 v2 动画图、九组动作、十六个视线方向。不同客户端可能会以不同尺寸显示头像。Dot 更换的是自己的聊天形象；Codex 更换的是本机桌面宠物。

## 想自己装

解压或克隆仓库，运行：

```sh
python skills/import-gpt-niang-pet/scripts/pet_tool.py install
```

Windows 上也可用 `py -3`。脚本会校验素材并装进本机 Codex；在 **Settings → Pets** 刷新后选 **GPT 娘**。不想解压时，脚本的 `github-link https://github.com/OWNER/REPO` 会生成[官方桌面安装链接](https://learn.chatgpt.com/docs/app/commands#pets)。Dot 也可以直接接收 `assets/gpt-niang-v2.png`，让它导入 Pets 并应用。

角色参考[T7moris/GPT-Niang](https://github.com/T7moris/GPT-Niang)，素材来源见 [NOTICE](NOTICE.md)。
