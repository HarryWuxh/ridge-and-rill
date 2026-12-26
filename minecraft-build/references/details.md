# 定稿资产：按实际构造选，不按名字套

[浏览全部资产](../assets/details/index.html) · [九件速览](../assets/atlas.png) · [机器索引](../assets/details/catalog.json) · [参考方向](projects.md)

来源是经筛选的定稿方块模型及其独立适配件，不是按截图重画，也不是外部地图包。原件、取样边界与版本账本留在原工程；此处只有归一化的局部方块、所需空位、灯光及接口。资产可独立查看，并非所有样段都能独立站立。取一种构造语言不等于给新项目强加整套风格。

直接建造请看[内置行为包和局域网清单](portable.md)。它们已包含定稿的可执行表示，无需原项目或 NumPy。下述 `details.py` 仅用于需要原始数组的高级离线处理。

## 点名蓝图时

按玩家的语言答复，直接展示或链接对应的本地文件，不用近似重画。首次看图无需坐标、联网或进入游戏。

- `island-home`（湖岛木屋 / Island Cottage）：给[外观](../assets/details/views/island-home-main.webp)和[逐层搭建图](../assets/island-home.html)，占地 11 × 11 格。图纸为中文，可用玩家的语言解释图例与各层。
- `garrison`（四塔兵营 / Four-Tower Garrison）：给[全景](../assets/details/views/garrison-main.webp)和[剖面](../assets/details/views/garrison-section.webp)，说明主厅、两翼、四座角塔和操场都包含在内。原朝向宽 87、深 58 格，转 90° 后宽深互换。分层地坪要结合现场高差校核。

上述尺寸是原模型水平范围，不含场地外的引路和边坡。看图不代表授权施工。

## 找件

| 需要解决的设计问题 | 整体和局部 ID | 取用前先看 |
| --- | --- | --- |
| 同款连廊如何转角，走廊灯是否偏轴 | court-arch · court-axis · upper-walk | 拱跨、地坪宽度、巡道进深分别测量。前两件为正交样段，不按包围盒直接叠放。 |
| 楼梯笨重，楼下仍要能用 | stair-shop | 低端接地、高端接楼，工坊从侧面进。还需配接收楼板和栏口。 |
| 露天水院、岛上居所 | water-niche · island-home | 水龛接两级池；小屋另做岸基与泊位。水和容器内容不交付。 |
| 广场太空，主路太窄 | market · turn-inlay · orchard-seat · cart-bay | 一边做活动、一边通过；以檐、柱和装卸净空决定摊位退距。 |
| 山路、街口与田间换高 | trail-rest · half-link · field-step | 样段含局部路基，不能沿中心线直接平铺。接头按实际地表高程重做。 |
| 主体、塔冠与两翼怎么分主次 | citadel · hearth-wall · forecourt · sluice · bridge-return | 前厅先接通生活区与花园。烟道不贴假窗；暗渠须保留过水空间。拱脚与窗台共同放样。 |
| 多层院堡与室内片段 | court-keep · stacks · reading · council · chandelier · bedchamber · orchard | 地下层低于入口；先走入门到两侧楼梯，再看内院树冠与窗线。吊梁上端须接结构梁。 |
| 大跨与透光 | cathedral · nave · rose · buttress | 先确定高窗、侧廊和屋面，再放飞扶壁。看另一侧视图，券下不能填实。 |
| 四塔合院与翼楼 | garrison · turret · arcade · dorm · map-room | 按不同地坪标高安放，不把翼楼压成同一层。截出的塔有接墙口。 |
| 深檐、窗廊、起居与工作区 | inn · bay · return-stair · reception · table · hearth | 花槽泥土和活板门是一组；楼梯留出到达层和头顶；背柜前留服务区。 |
| 城门、塔身和墙道 | gatehouse · twin · spire · crown · tall-bay · aperture · watch · lookout | 两层巡道独立量；楼梯口、窗台和垛口同查。白石角塔对接处不要复制原地形。 |
| 直段、转角、爬坡、出挑 | wall-bay · curtain · wall-corner · ramp · corbel · loggia · portal | 相邻段先核墙芯与内外朝向。并端不能各自再加一层垛口或照明。 |
| 跨越、下承与临水 | span · bracket · soffit · footbridge · pier | 两岸和中墩按新地形重做支承。拱脚落点与桥面不是同一标高，码头不可按原桩长猜水深。 |
| 街屋与院落 | stable · townhouse · lodge · cottage | 屋檐和门前缓冲带都计入用地，围场、巷道按新地块设计。 |
| 公共空间与水系 | tree · tree-court · cascade · rill · parterre · inlay | 单树与前庭是两个尺度的选项。池侧有出水口；先接池壁、泄水和承水面，再做动态测试。 |

同名白模与定稿没有尺寸兼容承诺。整栋与其局部、不同取景范围之间会重合，不能把各件计数求和当成项目用量，或把含家具的室内再贴入同一栋。图鉴标为剖视的图仅截去上层，显示尺寸仍为原件；构件、室内本身则为可单独提取的片段。颜色、玻璃、局部模型、环境光、水面和植物只作材质示意，非游戏截图。

### 新样段的适用边界

详见[落地示例](place.md)。敞棚、货位、半阶与菱纹取自同一街区，分别裁切，不能假定可拼成一整座广场。工坊和小屋去掉相邻墙、树与地表；地坪只取面层与嵌灯。柱拱和巡道去掉原转角干扰，归齐端部；长凳补齐对灯；水龛统一池底和端石，拿掉原场地独有光源；街口改露土侧边，山路补窄口和独立路基。独立件不继承整座城的补光。方块保留需要指定的朝向，围栏、窗格连接与楼梯拼角等邻格衍生状态须在新环境重验。

## 两层巡道拼接

[主次与节奏](hierarchy.md) 决定选有顶塔还是开敞巡台。以下是两组经过配对的局部接口，不意味着所有 ID 都可任意相接。需 NumPy；只算锚点，不写世界。

```sh
python3 -B scripts/joins.py tower-bay --turn 90
python3 -B scripts/joins.py step-deck --turn 270
```

`tower-bay` 连接 `watch` 和 `wall-bay`；`step-deck` 连接 `curtain` 和 `lookout`。按返回的两个锚点和同一转角分别 `place`。两端口的坐标指脚下承重块，不是脚部空气；两层推算的位移必须一致。两侧各检查三列完整铺面、两格显式净空和朝向。转角 `wall-corner` 另验两侧四个端口。这只证明接头，不保证整段适配任意地块；还需做地基、檐口避让和门到门通行验证。

## 在新项目取用

从技能根运行，Python 3.9+、NumPy。把输出放到新项目的空文件名，示例选用局部原点，不代表任一存档。先看模型与工程的目标版本是否兼容。

```sh
python3 -B scripts/details.py list
python3 -B scripts/details.py inspect inn
python3 -B scripts/details.py place inn --at 0 0 0 --turn 90 --out "$OUT/lodge-study.npz"
python3 -B scripts/details.py verify --graphics
```

- `inspect` 返回尺寸、锚点、已量的接口点、用量、视角及限制。静态文件为 `assets/details/<id>.npz`，只用 `np.load(path,allow_pickle=False)`。`ref` 是参考方向，不是原作署名。
- `--at X Y Z` 表示旋转后锚点的格坐标，未必是首层或可走点。北为 -Z，Y 向上。俯视顺时针整转，东转南。脚本同时转动状态和各层，不提供任意角旋转、缩放或镜像。`origin + 局部下标` 得到目标位置，`origin + anchor` 必须等于 `--at`。输出 `ports_json` 是转过的目标坐标和朝向。未列接口的样段应先量截面。
- 局部 `blocks[X,Y,Z]` 是 `palette` 索引，0 是无实体方块。只考虑非零格、`light_levels>0` 和 `clear` 标出的约束；其余格绝不表示可以清空。`clear` 为能确认的部分预留空气，可含不可见灯；不是全空间或可走性证明。`bearing` 为需要复查的接地格提示，不是填充指令。即使为零也要检查侧向接合、下部承重或上悬点。
- `ports` 是已取样的路面方块，不是玩家脚部坐标。接两件时先对向，确定相邻路面格，再平移第二件，保留半格和楼梯上升方向。对比接口两侧整条宽度、挑檐、窗洞、转身区、连续净高和人行碰撞。没有数据时不猜净宽。查看目标地块及外扩一圈，要有真实地面和邻房数据。
- `place` 输出的 NPZ 不是可导入的原生结构、现场测绘、差异计划或写入授权。只保留源方块表实际记录的状态，未记录的默认值不会自动恢复。不含容器内容、实体、牌文、群系或实时水流。落地前另做版本映射和非对称样段校准。按[检查矩阵](regression.md)处理地基、孔洞、断面、水路和异物；冲突先停，不以蓝图覆盖。不能把 `place` 输出直接传给现场门禁或游戏。

## 提取新资产

1. 固定用户授权的完整定稿，分别标出主结构、附属物、需空、接地点、断面与不属于本件的格子。先对照同一对象不同高度层。名单过滤不等于分离：例如庭院植栽、花槽土、石质楼板与烟囱可能看似天然材料。保留这些设计元素，剥离外部坡体和街道。切掉邻接结构时检查是否误切门扇、栏杆、床、花托和灯链。
2. 原始范围、证据和世界坐标只存项目。收紧局部包围盒，重编非重复状态表，保存五个数组。将导出反向映回定稿，在选区逐格比较**完整状态字符串**、灯和已确认空气；另查遗漏、误带及独立性。不能拿同一蓝图自比代替抽取审查。
3. 注册标签与局部接口，更新 `scripts/detail_gallery.py` 分组。变更到新目录先复绘、检查主视与背面，确认后再换入。`scripts/detail_render.py --out "$OUT/views"` 需要 C++17、NumPy 与支持 WebP 的 Pillow；`scripts/detail_gallery.py --out "$OUT"` 生成可离线浏览和打印的页面。只复绘个别件可在已有完整视图副本上指定 `--only ID`。不要复制项目渲染路径或对话日志。
4. 保留失败样例。`scripts/harness.py --graphics` 核对摘要、结构、六邻接、特定成对及贴靠状态、旋转、接口和图鉴；六邻接不证明半砖实体接触、可通行、灯光充分或水流正确。放到项目之后仍需[单独验收](evaluation.md)。
