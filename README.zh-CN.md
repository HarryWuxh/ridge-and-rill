<h1 align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-zh-sm.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-zh.jpg" width="100%" alt="山城营造录 · 用 Codex 等 AI Agent 建造 Minecraft 建筑的 Skill"></picture></a><br>
  <a href="#安装到-codex"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-zh.png" width="25%" alt="安装到 Codex"></picture></a><a href="#接入游戏"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-zh.png" width="25%" alt="接入游戏"></picture></a><a href="https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-zh.png" width="25%" alt="下载完整包"></picture></a><a href="README.md"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-zh.png" width="25%" alt="English"></picture></a>
</h1>

**山城营造录是让 Codex 等 AI Agent 帮你设计、建造和检查 Minecraft 建筑的 Skill。** 你说想住在什么地方、哪些东西舍不得拆，Agent 负责把想法做成方案。看过效果，直接用日常语言改；满意后可以拿图纸自己搭，或授权 Agent 在兼容的基岩版世界里试建。

[项目主页](https://harrywuxh.github.io/ridge-and-rill/?lang=zh) · [看作品](https://harrywuxh.github.io/ridge-and-rill/showcase.html) · [接入游戏](#接入游戏) · [English](README.md)

## 从一句话开始

> 用 $minecraft-build 帮我在湖边建个适合长期生存的小村。想在家门口钓鱼，岸边的老树别动。先给我看看整体效果。

[![麦帆渡，从湖面望向钟楼、磨坊和农田](https://harrywuxh.github.io/ridge-and-rill/images/readme/ferry.jpg)](https://harrywuxh.github.io/ridge-and-rill/showcase.html#ferry)

**麦帆渡** · 一个新会话里的 Agent 用这套技能从零设计的湖岸聚落。它没有拿到山城工程或之前的对话。[走进麦帆渡](https://harrywuxh.github.io/ridge-and-rill/showcase.html#ferry)

不需要先选蓝图，也不用先接入游戏。Agent 会安排建筑、道路和日常设施，检查方案后交给你看。有想法就接着说：

> 码头可以再热闹一点，住宅就照现在这样。帮我改好，再看看从船上望过去是什么样。

## 在已有世界里继续建

[![山城近景：正门镇的山脚集市与主堡廊下灯火](https://harrywuxh.github.io/ridge-and-rill/images/readme/walk.jpg)](https://harrywuxh.github.io/ridge-and-rill/showcase.html#city-title)

**第一期山城** · 从山脚集市到主堡和水院，场景在多轮反馈中逐步成形。[查看作品与幕后取舍](SHOWCASE.md)

有自己的世界？给 Agent 一张截图或已有模型，说清哪里想改、哪里要留。它会把新设计放回原场景里考虑，检查周边是否受影响。也可以只让它找问题。能验证到哪一步，取决于你提供的资料和授予的访问权限。

## 安装到 Codex

在电脑上打开一个本地项目，把这句话发到 **Codex 对话框**，不用打开终端：

```text
$skill-installer 请从下面的地址安装 minecraft-build 技能：
https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

也可[下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) 后[手动安装](minecraft-build/references/connect.zh-CN.md#安装)。新开会话，输入 `$minecraft-build` 选择技能。没看到就重启 Codex。

新会话里发送上面的湖村需求，或者直接描述你想建的地方。设计和改稿不需要开游戏。

## 接入游戏

**不知道自己的设备能用哪种方式？** 安装后直接发给 Agent：

```text
用 $minecraft-build 帮我把设计建到 Minecraft 里。先检查这台电脑的条件，
问我需要的游戏信息，帮我选合适的方式。先不要连接或修改世界。
```

- **[让 Agent 直连基岩版](minecraft-build/references/connect.zh-CN.md#开世界)**：在同一可信局域网打开可恢复的测试副本，把房主内网地址和端口私下交给本机 Agent。先授权核对世界身份，再由它检查空地；你确认范围后才施工和复查。
- **[在游戏里确认](minecraft-build/references/connect.zh-CN.md#行为包)**：使用支持导入的基岩版设备，让 Agent 准备行为包，你在游戏里确认放置。[示例行为包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack)
- **[照着图纸自己搭](https://harrywuxh.github.io/ridge-and-rill/island-home.html)**：想亲手建、使用 Java 版或设备不支持接入时，让 Agent 给你分层搭法。

内置施工工具只在兼容空位新增，不自动拆改已有建筑、搬动物品或放水。不保证所有主机或服务器均可连接。实机施工前请保留可恢复副本。[兼容性与完整接入指南](minecraft-build/references/connect.zh-CN.md)

[Skill 入口](minecraft-build/SKILL.md) · [可选建筑参考](minecraft-build/references/details.md) · [作品说明](SHOWCASE.md) · [下载技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

作品为经过建模和渲染的离线示例。下载包不含完整世界或宣传渲染器。

---

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md) · [MIT 许可](LICENSE) · [第三方许可](minecraft-build/NOTICE.md) · [Lucide 图标](docs/lucide/LICENSE)

宣传渲染图由 HarryWuxh 保留版权。独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
