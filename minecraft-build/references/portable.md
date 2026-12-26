# 随包施工工具

从 [快速开始](../START.md) 进入。工具只支持**获准且没有既有占用的新建**。蓝图可以放在任意工作目录，世界数据、施工记录和账号不得放入技能。任何站点先确认目标版、可恢复副本、玩家授权、完整影响区和可用承托。不能用试建绕开用户确认。

## 原理和边界

- [图鉴](../assets/details/index.html) 与 [目录](../assets/details/catalog.json) 给出模型、尺寸、局部锚点、开口和朝向。所填坐标为**锚点方块**，不是包围盒最低角。顺时针每转 90°，相对坐标 `(x,z) → (-z,x)`，同时转换方向状态。输入坐标由收件人选择；不需要知道原世界在哪里。
- [行为包](../assets/Builder.mcpack) 内置图鉴的可执行模型，实际清单以 `build.py list` 为准。`build.py` 直接读取包内同一份数据；只有维护者从 NPZ 重建资产库需要 NumPy。模型中的 `chain`、`bricks` 输出为 `iron_chain`、`brick_block`，隐藏灯用各级 `light_block_N`。不导入实体、物品、文字或方块实体内部数据。特殊状态不应凭空补全。
- 新建必须有已加载的空场地。程序检查目标及指定净空，最低层承托点的下格须为允许的普通实心地基，吊灯查顶梁；未列出的坐标不会主动写。它不判断整个结构的受力，架空件、桥墩、错层台地与剖开的构件仍需单独配套。地毯、门、床、叶片、相邻连接等可能受玩法更新影响，先在副本测试。
- **水景只交付干槽。** 水位记为必须留空的检查点，汇总中单列，不模拟水源或运行时流动。不得据此宣称水景已验收。对未知区块、保护对象、冲突或不支持的状态停止；不自动修正现场。
- 仅在主世界使用。保留至少两格无人缓冲区，所有涉及区块保持加载。人为隔离现场，避免其他客户端同时改动。检查不是事务锁；写入中断可能留下部分成果。停止后先核实现场，在世界副本恢复或复核新方案前禁止盲重试。完整测绘和旧址替换的额外要求见[现场操作](field.md)。

## A · 可导入的基岩版世界

清单设定最低引擎 `1.21.130` 和 `@minecraft/server 2.3.0`。这是目标合同，不是各设备的实测支持表。只启用一个 Builder 包；不同包共用 `mb:` 命名空间。导入并在副本中激活后，由主世界管理员玩家在聊天中发命令。**示例坐标不代表可用位置**。

```text
/scriptevent mb:list 1
/scriptevent mb:check inlay 0 100 65 100
/scriptevent mb:apply <检查返回的一次性码> BACKUP
/scriptevent mb:verify inlay 0 100 65 100
/scriptevent mb:stop now
```

- `list` 每页 10 件。`check ID 角度 X Y Z` 仅核对现场。角度 0/90/180/270；首例将检查 X=96…104、Z=97…103、Y=64 的地基和 Y=65 的铺装。不要连同示例一次性执行。
- `apply` 限同一玩家、同一轮预检、2400 游戏刻内。须已确认范围、恢复点和实际施工授权。再次预检后按主体、吊链、附着物和灯的顺序分批写入，每格复核空气，随后回读。`stop` 请求停止并撤销待执行码，不回滚。`verify` 仅检查实际名、给定状态和指定净空等，不给未知属性作保证。稳定重载后独立核查。
- 区块过大时先用独立小构件或按施工段另出自定义模型；不要移动其他玩家、修改加载设置或强行清空。微软参考：[脚本事件与命令权限](https://learn.microsoft.com/en-us/minecraft/creator/commands/commands/scriptevent?view=minecraft-bedrock-stable)、[方块及状态](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/vanillalistingsreference/blocks?view=minecraft-bedrock-stable)、[方块排列](https://learn.microsoft.com/en-us/minecraft/creator/scriptapi/minecraft/server/blockpermutation?view=minecraft-bedrock-stable)。

## B · Agent 生成自己的施工文件

在技能目录执行，输出到收件人的新项目，换成自己的坐标和空闲文件名。只有 Python 3.9+ 标准库；`-I -S` 不使用用户模块或 site-packages。要核算范围，先生成清单；生成清单或行为包不接触游戏。

```sh
python3 -I -S -B scripts/build.py plan cottage --at 100 65 100 --turn 90 --out ../house.json
python3 -I -S -B scripts/build.py pack --model assets/sample.json --out ../bench.mcpack
python3 -I -S -B scripts/build.py plan bench --model assets/sample.json --at 120 65 100 --out ../bench.json
```

[自定义样例](../assets/sample.json) 是一个格式试件。按实际设计另建 JSON，`id` 用小写字母和连字符，`cells` 为 `[相对X,相对Y,相对Z,内容]` 数组，不可重复。内容用基岩版方块名和可选的有类型状态字符串，不加命名空间前缀；数字 `-1` 是必空，`-2` 是地基方块本身，`-3` 是吊顶锚固方块本身，`-4` 是待放水空位。这四类都不写入。必须声明接触点，不能用任意命令或空气替换。单件每轴相对偏移不超过 192，最多 250000 个检查点。新材料先核对官方表，到独立测试世界验证，不接受来历不明的执行文件。自定义行为包走 A，指定新 ID。

## C · 独立局域网客户端

适用于允许本地访客、向客户端提供非空世界名和 LevelID、支持匹配 RakNet 协议和命令回执的私有基岩版世界。**不保证任意 Switch 世界可接入。** 这是单点直连客户端，既不是账号登录器也不是存档编辑器。没有微软会话、不代理账号、不绕过服务器认证，不支持强制资源包。内含 Go 源码、锁定依赖和许可证；接收方需有 Go 1.25+ 工具链。协议以展开后的 `vendor/github.com/sandertv/gophertunnel/minecraft/protocol/info.go` 为准，本包为 1.26.70 / 2259。版本不符即停，不让用户降级。

1. 先完成 B，保留清单摘要、范围及用户授权。展开到一个**不存在**的新目录。可在断网状态编译。以下示例把 `house.json` 和 `client` 放在技能的同级目录。
2. 以下预检、写入、复核命令是**分阶段模板**；分别取得授权再用。替换所有大写占位词；不要照抄执行整段。`HOST:PORT` 必须是收件人明确指定的私网 IPv4 和端口。身份核验也会进服，可能触发模拟。
3. `identify` 仅返回世界名、指纹和权限。由玩家核对世界、地标、当前维度和范围。`check` 按整份清单检测空气和指定地基；`-base` 须为实际统一地基材料。需要房主手动授予本次 LocalBuilder 操作员权限时，可在 check/apply/verify 后加 `-wait-op`，等最多 60 秒；程序不会提权。仅在信任的隔离局域网里操作。
4. `apply` 需指纹、计划和地基绑定的检查摘要及 `-backup`，再次完整检查后才执行。摘要不能代替人的授权。每批最多 8 条带实体排除和 `keep` 的写入；没有删除模式。停止、报错、断连可能有已发命令尚未确认。保存输出，重载后另跑 `verify`；不把命令回执当玩家体验验收。

```sh
python3 -I -S -B scripts/bundle.py lan --out ../client
cd ../client
go test -mod=vendor .
go build -mod=vendor -o builder .
./builder -server HOST:PORT -mode identify
./builder -server HOST:PORT -world WORLD -mode check -plan ../house.json -base stone
./builder -server HOST:PORT -world WORLD -mode apply -plan ../house.json -base stone -confirm CHECK -backup
./builder -server HOST:PORT -world WORLD -mode verify -plan ../house.json -base stone
```

Windows 编译时用 `builder.exe` 并从当前目录启动。没有 Go 或不能接入时仍可走 A 或 B。不要从别人的机器获取缓存、私有适配器或旧凭据。
