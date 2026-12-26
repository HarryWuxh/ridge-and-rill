# 白模试排与蓝图

精细建筑请改用[定稿资产](details.md)。以下为快速放样工具，ID 与定稿库独立。

[白模索引](../assets/studies.png) 前三项为组合场景，其他是 [可拆用的本地构件](../assets/parts/)。资产是按构造原则重新放样的原型，不是第三方下载文件、特定存档切片或实机截图。主要开间按步行设计，骑乘、大型装置、多人会车要另量净宽。用户只要建议时不用运行。

## 从需求反查

| 对象 | 构件 ID | 取用方法 |
| --- | --- | --- |
| 单体 | lodge / pavilion / stable | 开放穿堂客舍、平屋顶展亭、双栏棚。先按柱网、檐口与使用面选型，改跨度要重排屋架，不等比放大方块。 |
| 立面与视线 | gallery / screen / watch | 三联退窗、两层墙段、转角望楼。望楼分层转向，不自带上下交通；必须另找楼梯落点。 |
| 支承与过水 | viaduct / buttress / pier | 开腹桥、双肋托台、带桩栈桥。桥面到桥脚高度不等于岸顶高差，先定脚位再接路。栈桥不是已加防坠栏杆的成品。 |
| 路地与庭院 | ramp / bend / promenade / rosette / cistern | 半格坡、直角缓冲、树池坐凳、同坪拼花、静水池。需要跌水时单独设计水源、落差和溢流边界。 |
| 室内 | library / counter / refectory | 阅览位、柜台、长桌连通道。自带地坪，嵌入房间时在副本中指定唯一楼板所有者，同时调整净空、步行和支承，不覆盖另一份地坪。 |

## 立即试用

Python 3.9+。以下以技能目录为当前目录，`$OUT` 指向已存在的独立工作目录。核心不用网络或第三方库。输出路径必须尚不存在，失败不自动覆盖旧稿。

```sh
python3 -B scripts/kit.py list
python3 -B scripts/kit.py part gallery --palette coastal --turn 90 --mirror --out "$OUT/bay.json"
python3 -B scripts/kit.py build assets/scenes/crossing.json --out "$OUT/bridge.json"
python3 -B scripts/atlas.py --plan "$OUT/bridge.json" --out "$OUT/views.png"
python3 -B scripts/kit.py check "$OUT/approved.json" "$OUT/candidate.json"
```

`atlas.py` 需 Pillow；省略 `--plan` 会重画白模索引。玻璃、灯、植被、地毯等为简化外形。对 `materials` 换材，可在 `--plan` 旁提供 `--swatches 文件.json`，如 `{"terracotta":"a15c42"}`。缺已知色样时提示并回退示意色。`check` 比较两份已编译蓝图（0 一致 / 1 有差异 / 2 输入错误），不等于现场回读。预期应取独立批准稿，不能重新生成两份相同文件自证。不要把未批准的输出命名为已批准。

## 新场地

复制一个场景到项目目录进行适配：[负坐标与不同桩高](../assets/scenes/exhibit.json)、[高差与转角](../assets/scenes/crossing.json)、[双层拼接](../assets/scenes/corner.json)。例如：

```json
{"palette":"metro","parts":[
  {"key":"entry","part":"rosette","at":[0,0,0]},
  {"key":"hall","part":"pavilion","join":["entry.south","front"]}
],"routes":[["entry.north","hall.back"]]}
```

- `palette` 按 [角色表](../assets/palettes.json) 选 highland、coastal 或 metro；`materials` 可逐角色替换，如 `{"wall":"terracotta"}`。只接受同形、同用途的候选；检查器仅验证部分命名和形状，不能证明材质真实存在。主题不同先改体量与结构。
- `parts` 按放置顺序给唯一 `key` 和构件 `part`。位置二选一：`at` 是局部原点的目标 XYZ；`join` 把本件指定端口对接前件，自动算平移，不猜朝向。先 `mirror:true` 反射局部 X，再 `turn:0/90/180/270` 绕原点旋转，90 为 (x,z) → (-z,x)，北变东。端口要求反向、等宽、相邻、同高，不共享一排方块。
- `links` 显式核对同一组合的附加接缝，如上层口。`routes` 指定必须实际连通的端口对；省略时不保证全图连通。`open_ports` 是未声明接合的端点，逐个归为入口、外接需求或缺陷。组件只证明声明的步行带，不自动搜全地形。
- `bounds` 是一个闭盒，`keep` 是若干保护闭盒，覆盖实体、净空和支承需求。`ground` 是可作基础的已知实心闭盒列表，不能与实体或净空相撞；缺它时 `foundation=unverified`，有它也只说明声明匹配，仍要测地。闭盒为 `[x0,y0,z0,x1,y1,z1]`，两端包含。严禁将蓝图空位解释为现场清除许可。
- 项目特有构件放在场景的 `custom` 数组，不改安装目录。复制一个构件对象，换全新小写 ID，保留所有字段；不支持的方向状态、特殊方块与玩法交给项目适配器，不猜转换。

## 局部构件契约

读 [转角原型](../assets/parts/bend.json) 和 [托台原型](../assets/parts/buttress.json)。按 XYZ，Y 向上，北是 -Z。可含负数；原点不一定是包围盒角。元数据 `id / title / use / ref` 说明身份、用途、限制与[参考标签](projects.md)；自创时 ref 可填 original。

- `boxes`：每行是角色记号加一个闭盒，禁止重复实体，`air` 显式留空。未列坐标不表达任何覆盖意图。普通角色按原名；`cap/half/desk/crest` 追加 `:top` 或 `:bottom`；`stair/woodstair/tile` 如 `stair:E:top`，字母为高侧即完整立面所在方向，top 表示倒置。`lamp:hang` 为悬灯。原木默认竖直，叶需适配持久状态。不能忽略属性写成默认方块。
- `feet`：`[x,y,z,X,Z]` 是构件最低接触面的横向矩形，其下格输出为 `support_below`。它不是自动补柱。接触检查将楼梯、半砖分成 2×2×2，按共享面找通向支点的路径；连通不等于受力合理，须另看支承剖面。
- `walk`：`[x,y,z,X,Z,h]` 表示同层支承矩形，h=1 下半砖，h=2 整砖或上半砖。`ports` 字典值 `[x,y,z,方向,奇数净宽]` 定义末排中心。步行图仅连接四邻高差不超过半格的标注面，净空两格；真楼梯、门、骑乘、跳跃另测。
- 输出 `voxel-kit/1` 的 `blocks` 为 [x,y,z,记号]，`clear` 为应空坐标，`walk` 末列为两倍绝对表面高度，`bill` 是按记号计数的用量。适配器先拆记号，查 palette 与目标版本状态表，用少量不对称样段校准方向；校对灯、水、掉落、容器和碰撞。既不是原生 .mcstructure / .schem，也不能直接送入 NPZ 门禁或作为施工指令。
