# 山城营造录 · 让 Agent 帮你建 Minecraft

[English](https://github.com/HarryWuxh/ridge-and-rill#readme) · [中文](https://github.com/HarryWuxh/ridge-and-rill/blob/main/README.zh-CN.md)

把下面这条消息发给能联网、读写项目文件并运行本地命令的 Agent：

```text
帮我接入这个 Minecraft 建造技能：https://github.com/HarryWuxh/ridge-and-rill
在当前项目安装，检查环境并帮我连接游戏。进世界前先问我，不要放置方块。
```

Agent 会按[接入流程](https://github.com/HarryWuxh/ridge-and-rill/blob/main/AGENTS.md)安装并检查环境。无需手动下载、解压。已经安装就直接从 [SKILL.md](SKILL.md) 开始。安装不代表已连接游戏。

## 第一次试建

直接说你想建什么、怎么用。可以从下面两句话开始，也可以换成自己的想法。

> 想在湖心岛上盖间小木屋，门廊朝湖，进屋就能合成和存东西。

> 帮我建座中世纪兵营，四角有哨塔，营房围着露天训练场。

有场地截图就附上，没有也能先看离线方案。看过以后，可以接着说“门廊宽一点，屋子别往水里伸”。

## 再决定怎么建

- **自己搭**：说“给我一份能照着搭的图纸”。[逐层图示例](assets/island-home.html)
- **让 Agent 接入**：说“帮我判断这台设备怎么接入，先不要进游戏”。它会先核对环境，能直连时再由你授权。在兼容的基岩版测试副本中，内置工具只支持空位新增。
- **不直连**：支持导入的基岩版设备也可以由 Agent 准备行为包，你在游戏内确认。

[安装与接入](references/connect.zh-CN.md) · [Connection guide](references/connect.md) · [反馈](https://github.com/HarryWuxh/ridge-and-rill/issues)

转发时请保留完整压缩包。[MIT 许可](LICENSE) · [第三方声明](NOTICE.md)
