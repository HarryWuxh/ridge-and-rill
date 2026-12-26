# 山城营造录 · 用 Codex 等 AI Agent 建造 Minecraft 建筑的 Skill

让 Agent 规划场地、输出逐层蓝图，或在兼容的基岩版局域网中检查场地，经你授权后施工和复查。

[中文接入指南](references/connect.zh-CN.md) · [English: connect your agent](references/connect.md) · [手搭小屋](assets/island-home.html)

装好技能后，可直接发给 Codex：

> 使用 $minecraft-build 读接入指南，先问我游戏版本、开世界的设备和希望由谁放方块。检查本机条件，推荐直连、行为包或离线图纸中的一条。先别进服。

[项目主页](https://github.com/HarryWuxh/ridge-and-rill) · [MIT 许可](LICENSE) · [授权范围与第三方声明](NOTICE.md)

**请转发整个压缩包，不要只转发 SKILL.md、快捷方式或原电脑上的链接。** 解压后，`minecraft-build` 目录本身就是技能。可以把整个目录放入自己的 Agent 的 skills 目录，或让 Agent 直接读取其中的 [SKILL.md](SKILL.md)。不需要发送方的电脑、旧工程、原存档、在线图床或账号。

## 先用自己的场地试一遍

不必有城堡或现成存档。给出版本、用地大致长宽和高差、一条常走的路线、一个必须留下的东西即可。没有测绘时先做标明假设的样段。可以直接这样说：

- “用 $minecraft-build 帮我设计一座湖边生存小屋。可用 13 × 17 格，门朝南，保住东边大树。给我入口到工作台的平面、一个剖面和分层搭法，我自己建。”
- “用 $minecraft-build 改造 28 格长的集市连廊，三跨等宽。保留旧木梁和入口，两层通行，只做一层拱。先给转角样段和灯位，不写世界。”
- “用 $minecraft-build 规划山脚到湖岸的石路，连续三格宽，不做栈道。标出合流处和最高点；没测过的山背先不要定线。”

先看[实例与取舍](references/place.md)或直接翻[图鉴](assets/details/index.html)。没有游戏写入条件也可拿尺寸、用料与顺序手搭。Java 版可借用空间设计，方块名、朝向和命令要另做适配。

## 自己一层层搭

打开[湖边小屋逐层图纸](assets/island-home.html)。以门廊地板中心作零点，上北下南。先核对 Y −1 的 88 个承托位置，从 Y 0 的地板搭到 Y +13 的屋脊。每层有独立图例，编号跨层不变。小屋有 600 格方块和 1 个隐形光源；普通生存模式可改用可见灯，重新检查照度。床和炉具按[示例](references/place.md)另配。

换用图鉴中的其他 ID 时，可让 Agent 生成同样的独立 HTML。例如导出旋转后的集市敞棚（Python 标准库，选一个未使用的输出文件名）：

```sh
python3 -I -S -B scripts/layers.py market --turn 90 --out ../market.html
```

图纸按锚点相对坐标分层，大片地块按每层最多 16 × 16 格分图。编号区分同材质的不同朝向，转向后以当份图例为准。格数不等于背包物品数；门和床等联动件要按实际游戏规则整组放。无需执行世界命令。

## 不装开发工具也能试建

1. 打开 [离线图鉴](assets/details/index.html)，选一个 ID。建议首次在一个单独的测试世界使用 `inlay`，一块 9 × 7 的铜石地坪，共 63 格。
2. 在支持导入行为包和相应脚本 API 的**基岩版**设备上，打开 [Builder.mcpack](assets/Builder.mcpack)，只在可恢复的测试世界启用这一份行为包。需要管理员权限、允许命令。导入本身不会放方块。
3. 找平整石地，选第一个空气层的中心坐标 X Y Z，所有人站到施工范围两格以外。输入 `/scriptevent mb:check inlay 0 X Y Z`，用三个实际整数替换占位符。例如地面方块是 Y=64，锚点高度就填 65。先核对屏幕范围。
4. 确认有可恢复副本且确实要施工，再按游戏里返回的一次性提示执行。重新加载后用 `/scriptevent mb:verify inlay 0 X Y Z` 核对。不确认就不会施工。**只在空位新增，不挖地、不替换旧路，水景不自动放水。**

## 交给 Agent

可直接说：“使用 $minecraft-build，在新地块选一栋临水民房，先核对尺寸、地基与入口，再给我离线清单和效果图。不要连接游戏。” 需要自定义建筑或用电脑连接获准的局域网世界时，请看[独立施工手册](references/portable.md)。不具备兼容条件时不要假定能从主机导入插件或接入世界。

可选自检（在此目录执行，Python 3.9+ 标准库，Windows 可用 `py -3` 代替 `python3`）：

```sh
python3 -I -S -B scripts/bundle.py verify
python3 -I -S -B scripts/build.py check
python3 -I -S -B scripts/build.py list
```

`verify` 对照正式压缩包中的文件校验表；不是电子签名。开发目录没有发布校验表时只执行后两条。完整资产、预览与客户端源码都在包内，日常生成清单不用安装 pip 包。

独立社区项目，与 Mojang 或 Microsoft 无关联，未经两者批准。
