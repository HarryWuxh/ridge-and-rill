<h1 align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-zh-sm.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/ridge-zh.jpg" width="100%" alt="山城营造录 · 用 Codex 等 AI Agent 建造 Minecraft 建筑的 Skill"></picture></a><br>
  <a href="#安装到-codex"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/install-zh.png" width="25%" alt="安装到 Codex"></picture></a><a href="#接入游戏"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/connect-zh.png" width="25%" alt="接入游戏"></picture></a><a href="https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/zip-zh.png" width="25%" alt="下载完整包"></picture></a><a href="README.md"><picture><source media="(max-width: 940px)" srcset="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-zh-sm.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/readme/language-zh.png" width="25%" alt="English"></picture></a>
</h1>

**山城营造录是让 Codex 等 AI Agent 建造 Minecraft 建筑的 Skill。** 描述你的场地和想法，就能得到可照着搭的逐层蓝图。在兼容的基岩版世界里，Agent 还能进服检查场地，经你确认后施工并复查。

<p align="center"><a href="https://harrywuxh.github.io/ridge-and-rill/">图册</a> · <a href="https://harrywuxh.github.io/ridge-and-rill/island-home.html">逐层图</a> · <a href="minecraft-build/references/connect.zh-CN.md">手册</a> · <a href="README.md">English</a></p>

## 安装到 Codex

在电脑上打开一个本地项目，把这句话发到 **Codex 对话框**，不用打开终端：

```text
$skill-installer 请从下面的地址安装 minecraft-build 技能：
https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build
```

也可[下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) 后[手动安装](minecraft-build/references/connect.zh-CN.md#安装)。新开会话，输入 `$minecraft-build` 选择技能。没看到就重启 Codex。[Codex 技能说明](https://developers.openai.com/codex/skills/)

## 接入游戏

装好技能后就能开始设计。想把设计放进世界，按设备选一条路：

- **[局域网直连](#局域网直连)** · 本机 Agent 以 `LocalBuilder` 身份进入基岩版世界，无需行为包。
- **[行为包施工](#行为包施工)** · Agent 出包，你在基岩版游戏里执行，无需直连。
- **[照图手搭](https://harrywuxh.github.io/ridge-and-rill/island-home.html)** · Java 版、无法接入的主机或离线环境，都可以看逐层图。

### 局域网直连

1. **游戏里**：打开已备份的主世界测试副本，在设置中启用多人游戏和局域网可见性。保持世界开启，电脑与房主设备使用同一可信局域网。
2. **电脑上**：使用能运行本机命令、访问局域网的 Agent，准备 Python 3.9+ 和 Go 1.25+。随包客户端匹配协议 `2259`（`1.26.70`），目标需允许本地访客。[核对兼容条件、查找地址和端口](minecraft-build/references/connect.zh-CN.md#开世界)。
3. **回到 Codex**：在自己的私密会话里将 `HOST:PORT` 换成房主设备的内网 IPv4 和实际游戏端口，再发送：

```text
$minecraft-build 用随包的局域网客户端连接我的基岩版测试世界 HOST:PORT。
需要时先在本机编译。只授权 identify，返回世界名、指纹和权限就停下。
不检查场地，不放方块。
```

看到 `world=... fingerprint=... permission=...` 后，先和游戏里的世界名对照。每次请求完成后客户端都会离开。[连不上时按现象排查](minecraft-build/references/connect.zh-CN.md#排查)

<details>
<summary><strong>第一次试建：检查 9 × 7 铜石地坪</strong></summary>

<img src="https://harrywuxh.github.io/ridge-and-rill/inlay.webp" width="280" alt="63 格铜石地坪俯视图">

选一片远离出生点的平整石地，锚点取地面中心上方第一格空气。把示例坐标换成你的位置，保持区块加载，玩家和其他实体都退到施工范围及外围两格之外。

```text
$minecraft-build 世界名已核对，使用刚才的指纹。
在 100 65 100 预排 inlay，旋转 0 度，地基是 stone。
只运行 check，告诉我施工边界和冲突，等我确认。
```

示例会检查 63 格地基和 63 格空位。出现 `Clear.` 表示预检通过，这时还没有放置方块。[如何授权操作员、确认施工、保存重开后复查](minecraft-build/references/connect.zh-CN.md#试建)。

</details>

### 行为包施工

在支持导入的设备上用基岩版打开 [Builder.mcpack](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/Builder.mcpack)。在测试副本中激活行为包并启用命令。以主世界操作员身份在游戏聊天栏输入 `/scriptevent mb:list 1`，看到蓝图 ID 列表就说明行为包可用了。[用同一块地坪做预检和施工](minecraft-build/references/connect.zh-CN.md#行为包)。

请使用可恢复的副本。公开工具只在有承托的空位新增，不拆旧、不搬物品、不自动放水。两条路径都不保证适用于所有 Switch 世界。

## 从一句想法到一座聚落

> 给我建一座临湖生存基地。保留东边的大树，工坊放在码头旁边，让我看看晚上从船上回家的路线。先出设计，等我确认再动工。

[![麦帆渡，从湖面望向钟楼、磨坊和农田](https://harrywuxh.github.io/ridge-and-rill/images/readme/ferry.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**麦帆渡**由一个没有接触过山城工程和历史对话的新 Agent 从零设计。从码头上岸，透过两顶彩棚就能看见公厅；从桥头去农田，无需穿过民居。

[![山城近景：正门镇的山脚集市与主堡廊下灯火](https://harrywuxh.github.io/ridge-and-rill/images/readme/walk.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ridge)

**第一期山城**是这套技能的起点。从集市泉池沿山势拾级而上，入城后，灯火跟着拱廊自己的中轴转弯。[八幅离线渲染图和取景说明](SHOWCASE.md)。下载包不含完整世界或宣传渲染器。

### 建造资料

- **70 件蓝图 · 105 张技术图** · 解压[完整包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)后打开 `assets/details/index.html` 看[图鉴](minecraft-build/references/details.md)，或[导出旋转后的逐层图](minecraft-build/references/connect.zh-CN.md#离线)。
- [动线规划](minecraft-build/references/place.md) · [转角试排](minecraft-build/references/kit.md) · [楼梯、照明和水系巡检](minecraft-build/references/regression.md) · [回滚记录](minecraft-build/assets/build-record.md)

---

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md) · [MIT 许可](LICENSE) · [第三方许可](minecraft-build/NOTICE.md) · [Lucide 图标](docs/lucide/LICENSE)

宣传渲染图由 HarryWuxh 保留版权。独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
