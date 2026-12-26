# 山城营造录 · 用 Codex 等 AI Agent 建造 Minecraft 建筑的 Skill

**告诉 Agent 你想建什么。** `minecraft-build` 能把一句需求变成选址方案、逐层蓝图和方块清单。在兼容的 **Minecraft 基岩版**世界里，本机上的 Codex 还能通过局域网加入游戏，检查场地，经你确认后放置方块，再核对成品。

[English](README.md) · [安装到 Codex](#安装到-codex) · [接入游戏](#接入游戏) · [下载完整包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) · [八幅作品图](https://harrywuxh.github.io/ridge-and-rill/)

[![从正门镇看山城，第一期方块模型离线渲染](docs/images/ridge.jpg)](https://harrywuxh.github.io/ridge-and-rill/)

> “给我建一座临湖生存基地。保留东边的大树，工坊放在码头旁边，让我看看晚上从船上回家的路线。先出设计，等我确认再动工。”

## 安装到 Codex

在电脑上用 Codex 打开一个本地项目，把这句话发到 **Codex 对话框**，不用打开终端：

```text
$skill-installer 请安装 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 中的 minecraft-build 技能。
```

新开会话，输入 `$minecraft-build` 选择技能。没看到就重启 Codex。[手动安装和其他 Agent](minecraft-build/references/connect.zh-CN.md#安装) · [Codex 技能说明](https://developers.openai.com/codex/skills/)

## 接入游戏

装好技能后，Agent 就能设计建筑。要在游戏里放方块，按自己的设备选一条路：

| 你手上的环境 | 谁来放方块 | 下一步 |
| --- | --- | --- |
| 本机 Codex 和兼容的基岩版局域网世界 | Agent 以 `LocalBuilder` 身份进服，无需行为包 | [局域网直连](#局域网直连) |
| 基岩版支持导入行为包和使用命令 | Agent 出包，你在游戏里执行，无需直连 | [行为包施工](#行为包施工) |
| Java 版、无法接入的主机或还没打开游戏 | Agent 出图，你照图搭建 | [试读小屋逐层图](https://harrywuxh.github.io/ridge-and-rill/island-home.html) |

### 局域网直连

1. **游戏里**：先备份，在测试副本的主世界中操作。在多人游戏设置中打开多人游戏和对局域网玩家可见的选项。保持世界开启，电脑与开世界的设备使用同一个可信局域网，记下**开世界那台设备**的内网 IPv4 和实际游戏端口。
2. **电脑上**：使用能运行本地命令并访问局域网的 Agent，准备 Python 3.9+ 和 Go 1.25+。随包客户端匹配协议 `2259`（`1.26.70`），目标要允许本地访客。[怎么看地址、端口和兼容条件](minecraft-build/references/connect.zh-CN.md#开世界)。
3. **回到 Codex**：在自己的私密会话里将 `HOST:PORT` 换成上面的地址和端口，再发这句话：

```text
$minecraft-build 用随包的局域网客户端连接我的基岩版测试世界 HOST:PORT。需要时先在本机编译。只授权 identify，返回世界名、指纹和权限就停下，不检查场地、不放方块。
```

**怎么知道连上了？** 看到 `world=... fingerprint=... permission=...` 后，先和游戏里的世界名对照。客户端每次执行完都会离开，不需要一直挂在世界里。[连不上时按现象排查](minecraft-build/references/connect.zh-CN.md#排查)。

### 第一次试建：9 × 7 铜石地坪

<img src="minecraft-build/assets/details/views/inlay-main.webp" width="300" alt="63 格铜石地坪俯视图">

选一片远离出生点的平整石地，锚点取**地面中心上方第一格空气**。把示例坐标换成你的位置，保持区块加载，玩家和其他实体都退到施工范围及外围两格之外。

```text
$minecraft-build 世界名已核对。使用刚才的指纹，在 100 65 100 预排 inlay，旋转 0 度，地基是 stone。只运行 check，告诉我施工边界和冲突，等我确认。
```

示例会检查 63 格地基和 63 格空位。出现 `Clear.` 表示预检通过，这时还没有放置方块。[如何授权操作员、确认施工、保存重开后复查](minecraft-build/references/connect.zh-CN.md#试建)。

### 行为包施工

在支持导入的设备上用基岩版打开 [Builder.mcpack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack)。进入测试副本的设置，激活行为包并启用命令。以主世界操作员身份在游戏聊天栏输入 `/scriptevent mb:list 1`，看到蓝图 ID 列表就说明行为包可用了。[用同一块地坪做预检和施工](minecraft-build/references/connect.zh-CN.md#行为包)。

公开工具只在有承托的空位新增，不拆旧、不搬运物品、不自动放水。请使用可恢复的测试副本，两种方式都不保证能在任意 Switch 世界直连或导入。

## 从一座小屋到一整个聚落

[![麦帆渡，从湖面望向钟楼、磨坊和农田](docs/images/lake.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**麦帆渡**由一个没有接触过山城工程和历史对话的新 Agent 从零设计。从码头上岸，透过两顶彩棚就能看见公厅；从桥头去农田，无需穿过民居。[八幅离线渲染图和取景说明](SHOWCASE.md)。下载包不含完整世界或宣传渲染器。

- [70 件蓝图、105 张技术图](minecraft-build/references/details.md)：本地打开 `assets/details/index.html` 选件，或[导出旋转后的逐层图](minecraft-build/references/connect.zh-CN.md#离线)。
- [动线规划](minecraft-build/references/place.md) · [转角试排](minecraft-build/references/kit.md) · [楼梯、照明和水系巡检](minecraft-build/references/regression.md) · [回滚记录](minecraft-build/assets/build-record.md)。
- [参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md)。

原创代码、文档与蓝图采用 [MIT](LICENSE)，宣传图由 HarryWuxh 保留版权。[第三方许可](minecraft-build/NOTICE.md)。

独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
