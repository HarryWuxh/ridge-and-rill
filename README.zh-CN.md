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

**先设计整体，再决定每一栋怎么建。** 你说想怎样生活，Agent 据此安排建筑、道路和空地。沿路看，地标有主次，街区有共同的风格；走进去，每处空间都要够用。每次扩建，再把新旧方案放回同一片地形里看。

<a href="https://harrywuxh.github.io/ridge-and-rill/zh.html#why"><picture><source media="(max-width: 760px)" srcset="docs/images/readme/atlas-zh-sm.jpg"><img src="docs/images/readme/atlas-zh.jpg" width="100%" alt="麦帆渡的集市连着码头、住区和磨坊。大图另展示山城的主次轮廓和四塔兵营的剖面。"></picture></a>

在麦帆渡，下船就到集市。从这里过桥回家，或是沿田边去磨坊。 [看五张设计图解，拖动对比双钟坡改造前后 →](https://harrywuxh.github.io/ridge-and-rill/zh.html#why)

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
