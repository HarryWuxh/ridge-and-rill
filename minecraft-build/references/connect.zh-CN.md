# 让你的 Agent 接入 Minecraft

[English](connect.md) · [项目主页](https://github.com/HarryWuxh/ridge-and-rill) · [客户端源码](../lan/main.go)

想让 Agent 真正进入游戏，用**局域网直连**。想让它出方案、自己在游戏里执行，用[行为包](#行为包)。只要图纸就走[离线](#离线)。同一工地不要同时使用两种写入方式。无需另装 MCP 服务，也不要把游戏账号或密码交给 Agent。

## 安装

把[仓库链接](https://github.com/HarryWuxh/ridge-and-rill)发给可联网、能读写项目和运行本地命令的 Agent。也可以直接发：

> 帮我接入这个 Minecraft 建造技能：https://github.com/HarryWuxh/ridge-and-rill
> 在当前项目安装，检查环境并帮我连接游戏。进世界前先问我，不要放置方块。

Agent 按[接入流程](https://github.com/HarryWuxh/ridge-and-rill/blob/main/AGENTS.md)获取并校验技能，安装到项目，读取入口并检查环境。已经安装时直接使用 `python3 -I -S -B scripts/onboard.py doctor`。不需要手动下载或解压。离线设计无需 Go；`lan: compiled` 仅表示本地客户端可编译。缺少依赖时先征求同意，不自动更改系统。

**手动安装（可选）**

[下载技能包](https://github.com/HarryWuxh/ridge-and-rill/releases/latest/download/minecraft-build.zip)，解压后保留完整的 `minecraft-build` 目录。让 Agent 读取本地项目里的这个文件夹，或用它自带的技能安装功能加载整个目录。任选一种，只保留一份。

> 请读取项目里的 minecraft-build/SKILL.md，接下来用这个技能帮我建造。

> 我想建内置的湖岛木屋（island-home）。先给我看原版效果图和逐层搭建图。

加载后直接用日常语言交流。设计只需读取文件。直连游戏还需要 Agent 能在同一可信局域网的电脑上执行命令。不能运行本地工具时，先做设计和图纸。新项目文件放在技能目录外。

<details>
<summary>可选：用 Codex 安装</summary>

用 Codex 打开本地项目，发送：

```text
$skill-installer 请安装 https://github.com/HarryWuxh/ridge-and-rill/tree/main/minecraft-build 中的 minecraft-build 技能。
```

安装后新开会话。若手动安装，项目路径应为 `.agents/skills/minecraft-build/SKILL.md`。输入 `$minecraft-build`，看不到就重启 Codex。[Codex 技能说明](https://developers.openai.com/codex/skills/)

</details>

## 开世界

1. 先留可恢复备份，给测试副本起独立的名字。不要在唯一存档上试。进入主世界，让施工区域保持加载。
2. 在支持的设备上选“游戏 → 编辑世界 → 多人游戏”，打开“多人游戏”和“对局域网玩家可见”，重新进入副本。运行 Agent 的电脑和开世界的设备要在同一可信局域网里。[基岩版局域网说明](https://help.minecraft.net/hc/en-us/articles/35697355112717)
3. 在**开世界的设备**网络设置或路由器的已连接设备列表里查看内网 IPv4。再向房主确认游戏端口。自建基岩版服务器看 `server.properties` 的 `server-port`；常见端口是 `19132`，不保证每个世界都用它。同一台电脑也要用内网 IPv4，不能填 `localhost`。不确定就停下来确认，不扫描、不做公网端口转发，也不把地址发到公开问题区。[服务器说明](https://help.minecraft.net/hc/en-us/articles/49914677714957)
4. 本机准备 Python 3.9+ 和 Go 1.25+。随包客户端使用 RakNet，协议 `2259`（`1.26.70`）。目标必须允许本地访客、提供世界名和 LevelID，施工还需命令权限及回执。能看到房间不代表外部客户端一定能进。客户端不支持 Realms、微软账号登录、强制资源包或 Java 版服务器。Switch 如果满足条件可作为房主，程序运行在电脑上。不要为此关闭认证或放宽网络防护。

在私密会话中将 `HOST:PORT` 换成确认过的内网地址与端口，再发给 Agent：

```text
用随包的局域网客户端连接我的基岩版测试世界 HOST:PORT。需要时先在本机编译。只授权 identify，返回世界名、指纹和权限就停下，不检查场地、不放方块。
```

仅对已获准的单个测试副本，Agent 在技能目录运行 `python3 -I -S -B scripts/onboard.py identify --server HOST:PORT --allow-join`。这会临时编译客户端并只核对身份，不会检查场地或施工。只有 `world: identified_and_disconnected` 代表已核对并退出。

成功时会返回 `world="..." fingerprint=... permission=...`。先核对世界名和地标。`identify` 会以 `LocalBuilder` 短暂加入，可能触发游戏模拟，但不发施工命令。每次请求结束后角色都会离开，不是常驻聊天机器人。

## 试建

![9 × 7 铜石地坪](../assets/details/views/inlay-main.webp)

**一、选址。** 在远离出生点的地方找一片 9 × 7 平整石地，锚点是中心石块上方第一格空气。以 `100 65 100` 为例，X 96 至 104，Z 97 至 103，Y 64 为石头，Y 65 留空。玩家、客户端及其他实体都应在施工范围和外围两格之外。不要离开到区块卸载。

**二、只查不写。** 换成你的坐标，发送：

```text
世界名已核对。使用之前的指纹，在 100 65 100 预排 inlay，旋转 0 度，地基 stone。运行 check，列出范围和冲突，等我确认。需要操作员时用 -wait-op 等我手动授权。
```

房主可以在隔离的测试副本中，于 `-wait-op` 的 60 秒窗口内手动给本次加入的 `LocalBuilder` 操作员权限。`permission=2` 表示操作员。完成后撤除临时权限。检查通过应看到 126 个检查点、63 个拟写入位置、待放水 0 和 `Clear.`，此时还未放置。

**三、批准施工。** 亲自核对范围、恢复点和现场。决定执行后只授权这一份清单，要求使用本次预检返回的摘要。客户端会再查一次，分批放入空位并回读。`-backup` 只是承认已有备份，不会替你备份。中断可能留下部分成果，先检查，不要盲目重试。

**四、保存重开。** 保持工地加载，再做一次 `identify`。指纹相同后，请 Agent 对原清单执行 `verify`。自己沿边缘走一圈检查接缝和通行。指纹改变先重新确认身份。[完整的分阶段终端命令](connect.md#exact-commands-for-the-local-agent) · [中文施工手册](portable.md)

## 行为包

行为包在游戏内执行，不与 Agent 保持实时连接。清单声明最低引擎 `1.21.130` 和 `@minecraft/server 2.3.0`。在支持本地导入的设备上用 Minecraft 打开 [Builder.mcpack](../assets/Builder.mcpack)。编辑测试副本，选“行为包 → 可用 → Builder → 激活”，只激活一份。副本允许作弊和命令，由操作员进入主世界。[激活说明](https://help.minecraft.net/hc/en-us/articles/24120525083533) · [命令权限](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/scriptevent?view=minecraft-bedrock-stable)

1. 游戏聊天栏输入 `/scriptevent mb:list 1`，应看到十个蓝图 ID。
2. 按上面的场地要求准备好，替换坐标后输入 `/scriptevent mb:check inlay 0 100 65 100`。`0` 是旋转角度。
3. 核对范围、备份并决定施工后，由同一玩家按游戏返回的一次性 `mb:apply` 指令执行。过期就重新检查。`mb:stop` 请求停止，不会回滚。
4. 看到 `Readback OK` 后保存重开，用原坐标运行 `/scriptevent mb:verify inlay 0 100 65 100`。需要自己的设计时，请 Agent 按[自定义格式](portable.md)生成模型，再用 `build.py pack --model` 输出新的行为包。聊天内容不会自动同步到游戏。

## 离线

打开[湖边小屋逐层图](../assets/island-home.html)或[在线试读](https://harrywuxh.github.io/ridge-and-rill/island-home.html)。在技能目录执行以下命令，最后一行可换 ID 和输出文件名：

```sh
python3 -I -S -B scripts/bundle.py verify
python3 -I -S -B scripts/build.py list
python3 -I -S -B scripts/layers.py market --turn 90 --out ../market.html
```

## 排查

| 卡在哪里 | 应先检查 |
| --- | --- |
| 找不到技能 | 解压后是不是多套了一层目录，`SKILL.md` 和其他资源是否齐全。 |
| 连不上或超时 | 命令是否在本机执行、房间是否可见、地址端口、协议和访客策略。不关闭认证，可改用行为包或离线图纸。 |
| 没有操作员权限 | 房主决定是否在 `-wait-op` 期间授权，客户端不能自行提权。 |
| 场地检查失败 | 先看第一个失败位置、地基、加载范围和实体缓冲区，不自动清场。 |
| `mb:list` 没回应 | 检查是否激活、命令权限、维度及 API 版本。与直连是否成功无关。 |

公开工具不自动放水、搬运物品或替换旧建筑。独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
