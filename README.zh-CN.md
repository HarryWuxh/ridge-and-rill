# 山城营造录 · 面向 AI Agent 的 Minecraft 建造 Skill

**从一栋小屋到一整座村庄。** 告诉你的 AI Agent 想建什么，它就能在 Minecraft 里为你设计并建造精美、完整的建筑和建筑群。

从进门就能用的工作台，到连起住宅、集市和码头的街巷，它会把屋里屋外一起规划好。

**[看建造示例](#example)** · [开始使用](#start) · [接入游戏](#connect) · [为什么用它](#why) · [给 Agent 的接入说明](AGENTS.md) · [作品展示](#gallery) · [中文网站](https://harrywuxh.github.io/ridge-and-rill/zh.html) · [English](README.md)

<a name="example"></a>

## 一句话能建成什么样？

<a href="docs/images/cabin-island.webp"><img src="docs/images/cabin-island.webp" alt="湖心岛上的木屋，门廊朝向湖面" width="29%"></a> <a href="docs/images/barracks.webp"><img src="docs/images/barracks.webp" alt="主厅与高低错落的营房，四角各有一座哨塔" width="26%"></a> <a href="docs/images/ferry-shore.jpg"><img src="docs/images/ferry-shore.jpg" alt="麦帆渡全景，码头连着集市、住宅与田地" width="41%"></a>

**湖心岛小屋** · [站在门口看](docs/images/cabin-entry.webp)

```text
想在湖心岛上盖间小木屋，门廊朝湖，进屋就能合成和存东西。
```

**中世纪兵营** · [俯瞰训练场](docs/images/barracks-yard.webp)

```text
帮我建座中世纪兵营，四角有哨塔，营房围着露天训练场。
```

**湖畔村庄** · [从码头上岸](docs/images/arrival.jpg)

```text
我想在湖边建个村子。下船就能逛集市，再沿着小路走回家。
```

_小屋和兵营来自两个独立 Agent 的离线试作。村庄以经过多轮设计的麦帆渡为例。_

<a name="安装到-codex"></a>
<a name="start"></a>

## 把这条消息发给 Agent

Agent 会帮你安装 Skill、检查环境，无需手动下载或解压。需要能联网、读写项目文件并运行本地命令的 Agent。

```text
帮我接入这个 Minecraft 建造技能：https://github.com/HarryWuxh/ridge-and-rill
在当前项目安装，检查环境并帮我连接游戏。进世界前先问我，不要放置方块。
```

[给 Agent 的接入说明](AGENTS.md) · [手动下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

<details>
<summary>用 Codex 安装（可选）</summary>

我们用 Codex 制作了这个项目。你可以用任何能读取技能目录的 AI Agent。在 Codex 的本地项目中发送这句，安装后新开会话：

```text
$skill-installer 请安装 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 中的 minecraft-build 技能。
```

</details>

<a name="接入游戏"></a>
<a name="connect"></a>

## 怎样建进我的世界？

不打开游戏也能看方案、提修改。你确认并授权后，Agent 可以在兼容的基岩版空地上建造并复查。直连需要同一局域网。安装、入服和施工分别确认。

```text
我已打开基岩版测试副本。请先向我确认内网地址和端口，只核对世界身份，然后退出。不要检查场地或施工。
```

- **[基岩版局域网](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#开世界)**：先备份并打开测试副本，让 Agent 核对世界和空地。你单独授权后，它才会放置方块并复查。
- **[基岩版行为包](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#行为包)**：Agent 准备文件，你在支持导入的设备上确认施工。
- **[Java 版或手动搭建](https://github.com/HarryWuxh/ridge-and-rill/blob/main/minecraft-build/references/connect.zh-CN.md#离线)**：让 Agent 给出逐层图纸和用料清单，无需开放存档。

<a name="why"></a>

## 为什么用山城营造录？

**先设计整体，再决定每一栋怎么建。** 每栋建筑都在争当主角，整座城反而没有了中心。山城营造录让 Agent 从你想怎样生活出发，把地形、建筑和它们之间的空间放在一起设计，再用同一套标准判断每次改动是否让整体变得更好。

1. **从生活方式推导空间布局。** 从房间到街区，Agent 先理清哪些地方常要来回走，哪些活动需要彼此隔开，再顺着地势和水系组织空间。通行、停留和远眺需要的空地，与建筑一起规划。
2. **用主次和节奏串起空间。** 沿玩家的来路安排主景、转折和背景。建筑的高低、疏密和空间的开合决定了人先看见什么、在哪里转向、走近后又能发现什么。
3. **统一建筑语言，保留个体差异。** 整组建筑共享比例、结构和用材的规则，再按各自的功能与重要性分配体量和细节。即使分期扩建，新旧街区也能彼此呼应，各有面貌。
4. **让总图和方块尺度相互校准。** 总图划定每栋建筑能占多大地方，Agent 用方块实尺试建，反推结构、通行和使用至少需要多少空间。两者冲突时，重新推敲间距、朝向和体量，必要时重排总图。
5. **用整体体验检验每一次改动。** 从相同视角对比新旧方案，远看轮廓，沿途看空间变化，走进去检验日常使用。即使单栋更精美，只要它遮住主景或切断原有动线，就要回到布局重新设计。

[麦帆渡与双钟坡：看两座村庄如何共用一张总图 →](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html#twins)

<a name="gallery"></a>

## 作品展示

<a href="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/lake.jpg" alt="麦帆渡的湖岸村庄、钟楼和帆船" width="100%"></a>

**麦帆渡 · 从湖面看村庄**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/market.jpg" alt="穿过田园与喷泉的市集小路" width="49%"></a> <a href="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/arcade.jpg" alt="夜灯照亮通往主堡的石拱廊" width="49%"></a>

**山城 · 市集 · 山城 · 主堡回廊**

<a href="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg"><img src="https://harrywuxh.github.io/ridge-and-rill/images/terraces.jpg" alt="落日下的山城全景，石桥连接主堡和高塔" width="100%"></a>

**暮色山城**

[查看作品背后的设计过程 →](https://harrywuxh.github.io/ridge-and-rill/showcase-zh.html)

_作品均为离线模型渲染。麦帆渡的整村落地和山城旧建筑的改造还使用了额外的测绘与施工工具。_

---

[Skill 入口](minecraft-build/SKILL.md) · [可选建筑参考](minecraft-build/references/find.md) · [作品说明](SHOWCASE.md) · [下载技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)

[参与贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md) · [MIT 许可](LICENSE) · [第三方许可](minecraft-build/NOTICE.md) · [Lucide 图标](docs/lucide/LICENSE)

代码和蓝图采用 MIT 许可。宣传图为离线渲染，版权归 HarryWuxh 所有。下载包不含完整世界或宣传渲染器。

独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
