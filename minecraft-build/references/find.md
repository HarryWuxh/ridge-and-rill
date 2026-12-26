# 按需求找参考

先想清楚玩家要在哪里做什么，哪些条件不能动。按空间关系找最贴切的一项，不要求原话里有建筑名。要整组先看整体，要解决局部只查对应样段。下表是线索，不能证明适配。

| 需要解决的问题 | 候选（内部标识） | 对照重点 |
| --- | --- | --- |
| 水边安家，门廊看湖，回家合成和收纳 | island-home | 入口朝向、工作台和储物的相对位置；岸坡与泊位另做。 |
| 马厩、街屋、挑檐湖居或窄面渔舍 | stable · townhouse · lodge · cottage | 屋檐和门前缓冲带都计入用地，围场、巷道按新地块设计。 |
| 旅馆迎客、用餐、住宿与服务动线 | inn · bay · return-stair · reception · table · hearth | 花槽泥土和活板门是一组；楼梯留出到达层和头顶；背柜前留服务区。 |
| 驻军训练、角塔围院、营房与主厅 | garrison · turret · arcade · dorm · map-room | 按不同地坪标高安放，不把翼楼压成同一层。截出的塔有接墙口。 |
| 城堡基地、主塔与低翼，前庭接花园 | citadel · hearth-wall · forecourt · sluice · bridge-return | 前厅先接通生活区与花园。烟道不贴假窗；暗渠须保留过水空间。拱脚与窗台共同放样。 |
| 多层院堡、书厅、议事与起居 | court-keep · stacks · reading · council · chandelier · bedchamber · orchard | 地下层低于入口；先走入门到两侧楼梯，再看内院树冠与窗线。吊梁上端须接结构梁。 |
| 大教堂、高窗、大跨度通透空间 | cathedral · nave · rose · buttress | 先确定高窗、侧廊和屋面，再放飞扶壁。看另一侧视图，券下不能填实。 |
| 进城、登塔、守望与墙道 | gatehouse · twin · spire · crown · tall-bay · aperture · watch · lookout | 两层巡道独立量；楼梯口、窗台和垛口同查。白石角塔对接处不要复制原地形。 |
| 长墙分段、转角、爬坡、出挑 | wall-bay · curtain · wall-corner · ramp · corbel · loggia · portal | 相邻段先核墙芯与内外朝向。并端不能各自再加一层垛口或照明。 |
| 回廊转角、拱跨与走廊中轴 | court-arch · court-axis · upper-walk | 拱跨、地坪宽度、巡道进深分别测量。前两件为正交样段，不按包围盒直接叠放。 |
| 楼梯下面做工坊，工作时不挡人 | stair-shop | 低端接地、高端接楼，工坊从侧面进。还需配接收楼板和栏口。 |
| 街市、货摊与穿行，广场太空或路太窄 | market · turn-inlay · orchard-seat · cart-bay | 一边做活动、一边通过；以檐、柱和装卸净空决定摊位退距。 |
| 山路、街口与田间换高 | trail-rest · half-link · field-step | 样段含局部路基，不能沿中心线直接平铺。接头按实际地表高程重做。 |
| 跨谷、过水、码头靠泊与桥下净空 | span · bracket · soffit · footbridge · pier | 两岸和中墩按新地形重做支承。拱脚落点与桥面不是同一标高，码头不可按原桩长猜水深。 |
| 庭院树荫、溪流、跌水与花坛 | tree · tree-court · cascade · rill · parterre · inlay | 单树与前庭是两个尺度的选项。池侧有出水口；先接池壁、泄水和承水面，再做动态测试。 |
| 两级水池间的出水口 | water-niche | 水龛接上下池，先对水位与岸线；水流另验。 |

## 只展开候选

从技能根运行 `python3 -I -S -B scripts/build.py reference <候选ID> [其他候选ID ...]`，只取选中项的用途、限制、尺寸、接口和图像路径。不能执行命令时按标识在[索引](../assets/details/catalog.json)定位对应记录，按需看[图鉴](../assets/details/index.html)中那一件。无需原工程、游戏或额外依赖。

- 先查 `note` 和 `size`（宽、高、深）。朝向转 90° 后宽深互换。按入口、檐外通行、地坪高差、支承和保护对象验证可用范围。场地未知时说明假设，不把包围盒当成选址结论。
- 需要展示时打开 `views.main`；要确认院落、动线或背面再看 `section` 或 `back`（若有）。图像和 `layers` 路径相对技能根。只在要求手搭时给逐层图。不能从外观推断隐藏功能。
- **整体适合**：直接用相符的原图展示候选，围绕玩家的用途解释方案。**局部可借**：提取做法，按新址重排，改后的方案另出图。**没有合适的**：按[构造原则](design.md)自行设计。不要为迁就现成模型改玩家需求，也不要把参考图当成已改好的结果。
- 需要推敲场地关系时选读[实尺示例](examples.md)对应一节。只有落位、拼接或取原始方块时再读[模型与接口](details.md)。要查外部作品才翻[调研索引](projects.md)。
