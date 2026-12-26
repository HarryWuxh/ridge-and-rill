# Ridge & Rill · 山城营造录

一个面向 Minecraft 建造的开源 Agent 技能。先想清楚玩家从哪里来、要走到哪里，再决定山路怎么转弯、拱廊在哪里共柱、夜里哪一级台阶需要照亮。

[English](README.md) · [下载完整技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip) · [八幅作品图](https://harrywuxh.github.io/ridge-and-rill/) · [在线试读逐层图](https://harrywuxh.github.io/ridge-and-rill/island-home.html)

[![山城暮景：从正门镇望向城门、主堡与白塔](docs/images/ridge.jpg)](https://harrywuxh.github.io/ridge-and-rill/)

*第一期山城，从正门镇回看。按离线方块模型渲染，并非 Switch 实拍。*

**非官方项目，未获 Mojang 或 Microsoft 批准，也与二者无关联。**

## 从一座小屋开始

**自己搭。** 打开[湖边小屋逐层图](https://harrywuxh.github.io/ridge-and-rill/island-home.html)，以门廊地板中心为基准，先核对 88 个承托位置，再从地板搭到屋脊。看图不需要登录、连接游戏或安装开发工具。

**让 Agent 协助。** 解压[完整包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)，将整个 `minecraft-build/` 文件夹放入 Agent 的技能目录，或直接让它读取 [SKILL.md](minecraft-build/SKILL.md)。在 Codex 中可放到 `$HOME/.codex/skills/minecraft-build/`，再开一个新会话。不要只复制单个 Markdown 文件。

> 用 $minecraft-build 帮我设计一座湖边生存小屋。可用 13 × 17 格，门朝南，保住东边的大树。给我码头到工坊的路线、顺坡剖面和前三层搭法。没有测过的地形标成假设，只做离线设计。

**导出自己的图纸。** 在解压目录的上一级运行，Python 3.9+ 标准库即可：

```sh
cd minecraft-build
python3 -I -S -B scripts/bundle.py verify
python3 -I -S -B scripts/build.py check
python3 -I -S -B scripts/build.py list
python3 -I -S -B scripts/layers.py market --turn 90 --out ../market.html
```

打开 `market.html` 看转过 90 度的集市敞棚。换件时从 `list` 选 ID，或在本地打开 `assets/details/index.html` 看图鉴。每次导出使用新文件名。

## 选一项工作

| 想解决的问题 | 从这里开始 |
| --- | --- |
| 道路如何绕山、广场怎么留白 | [尺度与设计](minecraft-build/references/design.md) · [实例与取舍](minecraft-build/references/place.md) |
| 如何复用整栋、拱门和室内细节 | [70 件蓝图、105 张技术图](minecraft-build/references/details.md) · [逐层图工具](minecraft-build/scripts/layers.py) |
| 拱廊转角、楼梯、灯位有没有冲突 | [17 个白模构件](minecraft-build/references/kit.md) · [巡检矩阵](minecraft-build/references/regression.md) |
| 拆路后怎么恢复山体与植被 | [建造记录](minecraft-build/assets/build-record.md) · [测绘、回滚与重载](minecraft-build/references/field.md) |

## 从山城到麦帆渡

[![麦帆渡：从水面看码头、市集、钟楼和风磨](docs/images/lake.jpg)](https://harrywuxh.github.io/ridge-and-rill/#ferry)

**麦帆渡**是一次独立试用。新 Agent 没有拿到山城工程或历史对话，只从技能起步。沿栈桥上岸，两顶棚之间就是公厅；从石桥去农田也不需要穿过民居。

两组作品都使用了额外的设计和离线渲染工作。公开包提供可复用构件，不包含整个世界存档、宣传渲染器、游戏材质或光影包。[查看取景说明](SHOWCASE.md)。

## 可选的游戏施工

[首发下载](https://github.com/HarryWuxh/ridge-and-rill/releases/latest)提供完整包，也可单独获取包内的 `Builder.mcpack`。行为包清单声明最低版本 `1.21.130`、`@minecraft/server 2.3.0`，不代表已在所有设备实测，也不是 Switch 直装工具。Java 版可以参考设计，命令和状态需另行适配。

只在能恢复的**测试副本**中启用一份行为包。获授权的管理员可先用 `/scriptevent mb:list 1` 查看清单，再按[入门指南](minecraft-build/START.md)检查 `inlay` 小地坪。自定义模型和可选局域网客户端见[施工手册](minecraft-build/references/portable.md)。只在有承托的空位新增，不自动挖地、搬物品或放水。认可方案不等于授权施工；中断后先复测，保存重开后再巡检。

[如何贡献](CONTRIBUTING.md) · [反馈问题](https://github.com/HarryWuxh/ridge-and-rill/issues) · [安全说明](SECURITY.md)

原创代码、文档与蓝图采用 [MIT](LICENSE)；宣传图由 HarryWuxh 保留版权，第三方依赖沿用各自许可。[授权范围](minecraft-build/NOTICE.md)。
