# 山城营造录 · 面向 AI Agent 的 Minecraft 建造 Skill

**用一句话，让你的 Agent 在 Minecraft 里建一栋房子，或一整座村庄。** 先看方案，直接在对话里改。确认并授权后，Agent 可以在兼容的基岩版空地上建造并复查。

**[发给 Agent](#start)** · [接入游戏](#connect) · [给 Agent 的接入说明](AGENTS.md) · [作品展示](#gallery) · [中文网站](https://harrywuxh.github.io/ridge-and-rill/zh.html) · [English](README.md)

<a name="安装到-codex"></a>
<a name="start"></a>

## 把链接发给 Agent

用能联网、读写项目和运行本地命令的 Agent。它会帮你安装技能、检查环境，整个过程不用手动下载或解压。

```text
https://github.com/HarryWuxh/ridge-and-rill
```

如果 Agent 只介绍了项目，直接发这条消息：

```text
帮我接入这个 Minecraft 建造技能：https://github.com/HarryWuxh/ridge-and-rill
在当前项目安装，检查环境并帮我连接游戏。进世界前先问我，不要放置方块。
```

安装不会进游戏。要接入基岩版，请先打开测试副本，再私下确认主机地址、端口和入服权限。Agent 只核对世界身份就退出，施工另行授权。

[给 Agent 的接入说明](AGENTS.md) · [手动下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

<details>
<summary>用 Codex 安装（可选）</summary>

我们用 Codex 制作了这个项目。你可以用任何能读取技能目录的 AI Agent。在 Codex 的本地项目中发送这句，安装后新开会话：

```text
$skill-installer 请安装 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 中的 minecraft-build 技能。
```

</details>

### 选一座，试着建起来

这两套蓝图都在技能包里。把喜欢的那句发给 Agent，不开游戏也能先看原图。

<a href="minecraft-build/assets/details/views/island-home-main.webp"><img src="minecraft-build/assets/details/views/island-home-main.webp" alt="湖岛木屋: 双灯门廊、木骨山墙和烟囱" width="34%"></a> <a href="minecraft-build/assets/details/views/garrison-main.webp"><img src="minecraft-build/assets/details/views/garrison-main.webp" alt="四塔兵营: 主厅、两翼和四座角塔围合的营区" width="34%"></a>

**湖岛木屋** · 11 × 11 格 · [外观](minecraft-build/assets/details/views/island-home-main.webp) · [剖面](minecraft-build/assets/details/views/island-home-section.webp) · [逐层图](https://harrywuxh.github.io/ridge-and-rill/island-home.html)

```text
我想建内置的湖岛木屋（island-home）。先给我看原版效果图和逐层搭建图。
```

**四塔兵营** · 87 × 58 格 · [外观](minecraft-build/assets/details/views/garrison-main.webp) · [剖面](minecraft-build/assets/details/views/garrison-section.webp)

```text
我想建内置的四塔兵营（garrison）。先给我看整个营区的外观和剖面，告诉我需要多大场地。
```

<a name="接入游戏"></a>
<a name="connect"></a>

## 怎么建进我的世界？

设计不需要打开游戏。直连需要 Agent 能在同一局域网的电脑上运行命令。

```text
我已打开基岩版测试副本。请先向我确认内网地址和端口，只核对世界身份，然后退出。不要检查场地或施工。
```

- **[基岩版局域网](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#开世界)**：先备份并打开测试副本，让 Agent 核对世界和空地。你单独授权后，它才会放置方块并复查。
- **[基岩版行为包](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#行为包)**：Agent 准备文件，你在支持导入的设备上确认施工。
- **[Java 版或手动搭建](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#离线)**：让 Agent 给出逐层图纸和用料清单，无需开放存档。

<a name="gallery"></a>

## 作品展示

<a href="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg" alt="麦帆渡的湖岸村庄、钟楼和帆船" width="100%"></a>

**麦帆渡**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg" alt="穿过田园与喷泉的市集小路" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg" alt="夜灯照亮通往主堡的石拱廊" width="49%"></a>

**山城 · 市集 · 山城 · 主堡回廊**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg" alt="落日下的山城全景，石桥连接主堡和高塔" width="100%"></a>

**暮色山城**

[查看作品背后的设计过程 →](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html)

_作品均为项目模型的离线渲染。山城旧建筑的改造另用了项目工具。_

---

[Skill 入口](minecraft-build/SKILL.md) · [可选建筑参考](minecraft-build/references/details.md) · [作品说明](SHOWCASE.md) · [下载技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md) · [MIT 许可](LICENSE) · [第三方许可](minecraft-build/NOTICE.md) · [Lucide 图标](docs/lucide/LICENSE)

代码和蓝图采用 MIT 许可。宣传图为离线渲染，版权归 HarryWuxh 所有。下载包不含完整世界或宣传渲染器。

独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
