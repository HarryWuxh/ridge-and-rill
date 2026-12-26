# 山城营造录 · 给 Codex 等 AI Agent 的 Minecraft 建造 Skill

告诉 Agent，你想从哪里看见家，走近时又舍不得哪处细节。它会为你规划整片建筑，按反馈改稿、检查，并给出能照着搭的图纸。在兼容的基岩版里，还可以授权它在空地试建并复查。

**[安装到 Codex](#start)** · [能接入我的游戏吗？](#connect) · [English](README.md) · [网站](https://harrywuxh.github.io/ridge-and-rill/zh.html) · [作品故事](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html)

![山城全景](https://harrywuxh.github.io/ridge-and-rill/images/ridge.jpg)

## 主堡要醒目，小亭也要找得到。

> “我从花园望过去，一眼就能认出主堡，却总看不清该在哪儿拐上露台。能让路边的小亭也好认一点，又不把它盖成第二座塔吗？”

Agent 保留了高塔原来的高度，把层层实顶打开，让四道石肋托起灯亭，肋间露出天空。小亭沿用同样的深色屋面，屋脊却低低地落在石廊转角。

<a href="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-before.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-before.png" alt="小亭的浅色檐墙和身后的窗台连成一片。" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-after.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/gardenview-after.png" alt="塔冠透出天空，小亭标出转弯，石廊把两处连起来。" width="49%"></a>

> “可别把小亭改成一块平顶。那是我每天拐去露台的地方。远看让它安静一点，走到檐下，我还想看到石拱里那盏灯。”

八根柱子留在原位。厚檐退开，露出柱头、拱腹和吊灯。两根柱子之间，照旧能穿过去。

<a href="https://harrywuxh.github.io/ridge-and-rill/images/below-before.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/below-before.png" alt="厚檐压住入口，拱藏在后面。" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/below-after.png"><img src="https://harrywuxh.github.io/ridge-and-rill/images/below-after.png" alt="檐口收薄，拱和吊灯成了眼前的主角。" width="49%"></a>

**[换个机位，看看沿廊转弯和回望梯口的变化 →](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html#tower)**

_山城设计记录改写，非逐字对话。同组前后图来自相同机位的离线模型。已有世界的测绘与改建另用了项目工具。_

<a name="安装到-codex"></a>
<a name="start"></a>

## 用 Codex 试试，不必先开游戏

在电脑上打开一个本地项目，把下面这句话发到 **Codex 对话框**：

```text
$skill-installer 请从 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 安装 minecraft-build 技能。
```

安装后新开会话。没看到技能就重启 Codex。试试这句，或换成你自己的想法：

```text
$minecraft-build 我想在临湖的山坡上建一座能长期住的城堡。从船上要能认出回家的主堡，靠岸后沿城墙走，不看路牌也能找到花园入口。转角留座能歇脚的小亭，石拱下挂一盏灯。别让一排塔顶把山脊全挡住。先给我看方案，不连接游戏。
```

看过第一版，你可以继续说：

```text
小亭我很喜欢，尤其是走到下面抬头看见的拱和灯。可从船上看，它比主堡还抢眼。别把主堡加高，也别把亭子拆了。能让我从水上、沿墙转弯和站在檐下各看一次改前改后吗？
```

也可以 [下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) 或看 [手动安装和其他 Agent 的用法](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#安装)。

<a name="接入游戏"></a>
<a name="connect"></a>

## 怎么接入游戏？

安装不会自动进服。先把判断设备和版本的工作交给 Agent：

```text
$minecraft-build 我想把方案建到我的世界里。先问我用什么设备和游戏版本，检查本机条件，告诉我下一步怎么做。先不要连接游戏或修改世界。
```

- **[兼容的基岩版局域网](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#开世界)**：备份后，在同一可信局域网开启测试副本，打开多人游戏和局域网可见。私下提供主机内网地址和端口，先只核对世界，再检查空地。你确认范围并另行授权后，Agent 才试建并回读。
- **[可导入行为包的基岩版](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#行为包)**：Agent 准备行为包，你在测试副本中导入、预检、确认和复核。
- **[Java 版或只想自己搭](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#离线)**：让 Agent 按版本给你整理分层搭法，无需开放世界。

随包工具只在兼容的基岩版空位新增，不自动拆改旧建筑、搬动物品或放水。能否直连取决于设备、版本与权限。

## 没有城墙，湖村靠什么认路？

一个没有看过山城工程或聊天记录的新 Agent，只带着 Skill 设计了麦帆渡。船上看，会堂钟楼高过屋脊；走上码头，两座摊棚把台阶框在正中。后来接入旧村时，18 栋老房子各留原位，树林仍分隔着两片屋顶。

<img src="https://harrywuxh.github.io/ridge-and-rill/images/ferry-shore.jpg" width="49%" alt="水上看钟楼"> <img src="https://harrywuxh.github.io/ridge-and-rill/images/arrival.jpg" width="49%" alt="码头看街口">

[从湖上走到老村，看两村总图 →](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html#ferry)

---

[Skill 入口](minecraft-build/SKILL.md) · [可选建筑参考](minecraft-build/references/details.md) · [作品说明](SHOWCASE.md) · [下载技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md) · [MIT 许可](LICENSE) · [第三方许可](minecraft-build/NOTICE.md) · [Lucide 图标](docs/lucide/LICENSE)

代码和蓝图采用 MIT 许可。宣传图为离线渲染，版权归 HarryWuxh 所有。下载包不含完整世界或宣传渲染器。

独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
