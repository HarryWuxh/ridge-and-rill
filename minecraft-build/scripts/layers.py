"""Printable, offline hand-building sheets from the same palette and rotations as build.py."""

import argparse
import base64
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build

NAMES = {
    "spruce_planks": "云杉木板", "dark_oak_planks": "深色橡木板", "spruce_fence": "云杉栅栏",
    "stripped_spruce_log": "去皮云杉原木", "dark_oak_log": "深色橡木原木",
    "spruce_stairs": "云杉楼梯", "stone_bricks": "石砖", "stone_brick_slab": "石砖台阶",
    "polished_andesite": "磨制安山岩", "deepslate_brick_stairs": "深板岩砖楼梯",
    "deepslate_brick_slab": "深板岩砖台阶", "deepslate_bricks": "深板岩砖",
    "deepslate_tiles": "深板岩瓦", "lantern": "灯笼", "glass": "玻璃", "glass_pane": "玻璃板",
    "barrel": "木桶", "crafting_table": "工作台", "calcite": "方解石", "brick_block": "红砖块",
    "azalea_leaves_flowered": "盛开的杜鹃树叶",
}
MARKS = {build.FLOOR: "F", build.CEILING: "C", build.WATER: "W", build.CLEAR: "·"}
STYLE = """
*{box-sizing:border-box;letter-spacing:0}body{margin:0;background:#fafaf6;color:#203333;font:15px/1.6 system-ui,sans-serif}
main{max-width:960px;margin:auto;padding:26px 18px}h1,h2{line-height:1.3}a,small{color:#086a62}
header,section{border-top:2px solid #214747;padding:14px 0}img{width:100%;max-height:340px;object-fit:contain}
nav{display:flex;flex-wrap:wrap;gap:12px;padding:12px 0}table{border-collapse:collapse;font-variant-numeric:tabular-nums}
.scroll{overflow:auto}.map{margin:10px auto}.map td,.map th{min-width:30px;height:30px;text-align:center;font-size:13px}
td{border:1px solid #c3ceca}.key{width:100%;margin:10px 0 22px}.key td{padding:4px 9px;overflow-wrap:anywhere}
.key td:first-child,.key td:last-child{width:64px;text-align:center;font-weight:650}
code{font-size:13px;color:#506161}.empty{color:#758784}.support{background:#e2e5e1}
.wet{background:#c2e4f1}.light{background:#ffe6a6}.pin{outline:2px solid #b44926;outline-offset:-2px}
.m0{background:#c6ddd6}.m1{background:#f1d9c0}.m2{background:#d6dcef}.m3{background:#ead6d7}
@media screen and (max-width:430px){main{padding:18px 10px}.map td,.map th{min-width:24px;height:25px;font-size:12px}
.key td:first-child,.key td:last-child{width:48px}.key td{padding:5px 4px}h2{font-size:18px}}
@media print{body{background:white;font-size:11px}main{padding:0}nav,a[href="#top"]{display:none}
section{break-before:page}.map td,.map th{min-width:7mm;height:7mm;font-size:10px}
.scroll{overflow:visible}tr,.map{break-inside:avoid}*{print-color-adjust:exact}code{font-size:10px}}
"""


def describe(row):
    n, states, _ = row
    label = [NAMES.get(n, "")]
    if "weirdo_direction" in states and n.endswith("_stairs"):
        label.append("高端向" + "东西南北"[states["weirdo_direction"]])
    if "upside_down_bit" in states:
        label.append("倒置" if states["upside_down_bit"] else "正放")
    if "pillar_axis" in states:
        label.append("轴 " + states["pillar_axis"].upper())
    if "minecraft:vertical_half" in states:
        label.append("上半" if states["minecraft:vertical_half"] == "top" else "下半")
    if n == "lantern":
        label.append("悬挂" if states.get("hanging") else "落地")
    if n.startswith("light_block_"):
        label.append("隐形光源，生存手搭另配可见灯")
    if n == "barrel" and "facing_direction" in states:
        label.append("开口向" + "下上北南西东"[states["facing_direction"]])
    raw = n + " " + " ".join(k + "=" + build.encode(v) for k, v in states.items())
    return escape(" ".join(label)) + " <code>" + escape(raw) + "</code>"


def sheet(name, turn=0):
    model = build.library().get(name)
    if model is None:
        raise ValueError("unknown asset")
    # The anchoring height is only used to pass the planner's world bounds.
    p = build.plan(name, model, [0, 100, 0], turn)
    pal = p["palette"]
    layers = defaultdict(dict)
    total = Counter()
    for x, y, z, i in p["cells"]:
        layers[y - 100][x, z] = i
        total[i] += 1
    (x0, _, z0), (x1, _, z1) = build.summary(p)["bounds"]
    notes = [describe(row) for row in pal]
    title = escape(model["title"])
    hidden = {i for i, row in enumerate(pal) if row[0].startswith("light_block_")}

    def legend(counts):
        items = "".join(
            f"<tr><td>{i+1}</td><td>{notes[i]}</td><td>{counts[i]}</td></tr>"
            for i in sorted(counts) if i >= 0
        )
        return ('<table class="key"><tr><th>编号</th><th>材料与状态</th><th>格数</th></tr>'
                + items + "</table>") if items else ""

    def cell(pos, y, i):
        if i is None:
            return '<td class="pin"></td>' if pos == (0, 0) and y == 0 else "<td></td>"
        if i < 0:
            cls = "wet" if i == build.WATER else "empty" if i == build.CLEAR else "support"
        else:
            n = pal[i][0]
            if i in hidden or n.endswith(("lantern", "froglight")):
                cls = "light"
            elif any(t in n for t in ("spruce", "oak", "barrel", "crafting_table")):
                cls = "m1"
            elif "glass" in n:
                cls = "wet"
            elif "leaves" in n or "grass" in n:
                cls = "m0"
            elif "brick_block" in n or "copper" in n:
                cls = "m3"
            else:
                cls = "m2"
        pin = " pin" if pos == (0, 0) and y == 0 else ""
        return f'<td class="{cls}{pin}">{MARKS[i] if i < 0 else i+1}</td>'

    preview = build.SOURCE / "views" / (name + "-main.webp")
    pic = ""
    if not turn and preview.exists():
        encoded = base64.b64encode(preview.read_bytes()).decode("ascii")
        pic = f'<img src="data:image/webp;base64,{encoded}" alt="离线示意图">'
    nav = "".join(f'<a href="#y{y}">Y {y:+}</a>' for y in sorted(layers))
    solid = sum(n for i, n in total.items() if i >= 0 and i not in hidden)
    lights = sum(total[i] for i in hidden)
    parts = [f"""<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · 逐层图</title><style>{STYLE}</style><main id="top"><header>
<small>MINECRAFT　/　{escape(name)}　/　顺时针 {turn}°</small><h1>{title}</h1>{pic}
<p>方块 {solid} 格，另有隐形光源 {lights} 格、预留水位 {total[build.WATER]} 格。按占格统计，不是合成配方或物品数。</p>
<p>上北下南，向东 +X，向南 +Z。以锚点为 (0,0,0)，所有层用相对坐标。红框标出图内锚点（不一定放方块）。先核地基、门口和净空；楼梯看高端及正倒，挂灯、门和植栽等有支撑后再补。非实体填充不能代替承托。</p>
<p>数字对应材料表，底色只辅助区分。F 为已有地基，C 为已有顶梁，· 必须留空，空白不在本件范围。W 仅预留水位，不逐格放水；先接上下游、验干槽。生存手搭需另验光照与可用材料。</p>
<nav>{nav}</nav></header><h2>用料总表</h2>{legend(total)}"""]
    for y, cells in sorted(layers.items()):
        first = True
        for top in range(z0, z1 + 1, 16):
            for left in range(x0, x1 + 1, 16):
                xs = range(left, min(x1 + 1, left + 16))
                zs = range(top, min(z1 + 1, top + 16))
                counts = Counter(cells[x, z] for z in zs for x in xs if (x, z) in cells)
                if not counts:
                    continue
                ident = f' id="y{y}"' if first else ""
                first = False
                parts.append(f'<section{ident}><a href="#top">返回层目录</a>'
                             f'<h2>Y {y:+}　/　X {xs[0]}…{xs[-1]}　 Z {zs[0]}…{zs[-1]}</h2>'
                             '<div class="scroll"><table class="map"><tr><th>Z/X</th>'
                             + "".join(f"<th>{x}</th>" for x in xs) + "</tr>")
                for z in zs:
                    row = "".join(cell((x, z), y, cells.get((x, z))) for x in xs)
                    parts.append(f"<tr><th>{z}</th>{row}</tr>")
                parts.append("</table></div>" + legend(counts) + "</section>")
    return "".join(parts) + "</main></html>"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset")
    parser.add_argument("--turn", type=int, choices=(0, 90, 180, 270), default=0)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        html = sheet(args.asset, args.turn)
        with args.out.open("x", encoding="utf-8") as fp:
            fp.write(html)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
