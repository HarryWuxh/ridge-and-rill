# 山城营造录 · 面向 AI Agent 的 Minecraft 建造 Skill

**用一句话，让你的 Agent 在 Minecraft 里建一栋房子，或一整座村庄。** 先看方案，直接在对话里改。确认并授权后，Agent 可以在兼容的基岩版空地上建造并复查。

**[下载 Skill](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)** · [接入游戏](#connect) · [作品展示](#gallery) · [中文网站](https://harrywuxh.github.io/ridge-and-rill/zh.html) · [English](README.md)

<a name="安装到-codex"></a>
<a name="start"></a>

## 用你自己的 Agent 开始

[下载 ZIP](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)，把解压后的整个 `minecraft-build` 文件夹放进 Agent 能读取的项目里，再发给它这句话：

```text
请读取项目里的 minecraft-build/SKILL.md，接下来用这个技能帮我建造。
```

已支持 Skill 的 Agent 也可以直接导入整个目录。

<details>
<summary>用 Codex 安装（可选）</summary>

我们用 Codex 制作了这个项目。你可以用任何能读取技能目录的 AI Agent。在 Codex 的本地项目中发送这句，安装后新开会话：

```text
$skill-installer 请安装 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 中的 minecraft-build 技能。
```

</details>

### 试试这两句话

> 帮我在湖边建一栋两层木屋，一楼做工坊，二楼能看湖。

> 帮我建一座中世纪渔村，用小路把码头、集市和住家连起来。

想改就接着说：“把码头加宽一点。” 不用重新描述整座村庄。

<a name="接入游戏"></a>
<a name="connect"></a>

## 怎么建进我的世界？

设计不需要打开游戏。直连需要 Agent 能在同一局域网的电脑上运行命令。

```text
我想把方案建到游戏里。帮我检查设备和版本，告诉我怎么接入。先不要连接或修改世界。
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
