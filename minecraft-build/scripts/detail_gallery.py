"""Lay out the verified local views, with the same spreads for print and screen."""

import argparse
import json
from html import escape
from pathlib import Path

if __package__:
    from .details import ROOT, catalog, digest, require
else:
    from details import ROOT, catalog, digest, require

STYLE = """
*{box-sizing:border-box;letter-spacing:0}
:root{--ink:#1d3331;--muted:#54635d;--rule:#c9ccc4;--red:#964e31;--paper:#f6f4ee}
body{margin:0 auto;width:min(1440px,100%);background:var(--paper);color:var(--ink);font:16px/1.6 "PingFang SC","Microsoft YaHei",sans-serif}
h1,h2,h3,p,figure,figcaption{margin:0}
a{color:inherit;text-underline-offset:5px}
a:hover{color:var(--red)}
b,small,.digits,code{font:500 14px/1.55 ui-monospace,"SFMono-Regular",monospace;font-variant-numeric:tabular-nums}
b{color:var(--red)}
main,.poster{padding:36px 48px 45px}
h1,h2,h3{font-family:"Songti SC","STSong",serif}
h1{font-size:42px}
h2{font-size:26px}
h3{font-size:23px}
p{color:var(--muted)}
nav,header,footer,.index,.label,.figures{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
header{border-top:1px solid var(--ink);padding-top:12px}
nav{flex-wrap:wrap;padding:16px 0;margin-top:24px;border-block:1px solid var(--rule)}
nav a{text-decoration:none;font-weight:600}
nav small{margin-left:7px;color:var(--red)}
.index{margin-top:8px;align-items:center}
.index p{max-width:49em}
.gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 22px;margin-top:22px}
.gallery a{text-decoration:none}
.gallery img{width:100%;height:255px;object-fit:contain;display:block}
.gallery .label{align-items:center;border-bottom:1px solid var(--rule);padding:10px 0}
.gallery .label span{font-size:15px}
main{padding-top:15px}
.figures{align-items:start;gap:4%}
figure{min-width:0;width:48%}
figure img{display:block;width:100%;height:480px;object-fit:contain}
figure a{display:block}
.caption{margin-top:6px;border-top:1px solid var(--rule);padding-top:14px}
.caption p{margin:8px 0;max-width:40em;font-size:15px}
.digits,code,small{color:var(--muted)}
code{overflow-wrap:anywhere}
footer{border-top:1px solid var(--rule);padding-top:12px;margin-top:22px;color:var(--muted);font-size:13px}
@media screen and (max-width:900px){
 .gallery{grid-template-columns:repeat(2,minmax(0,1fr))}
 main,.poster{padding:20px}
 .index,.figures{display:block}
 figure{width:100%;margin-bottom:20px}
 figure img{height:auto;max-height:520px}
 .label{flex-wrap:wrap}
 h1{font-size:32px}
 .gallery img{height:170px}
 .gallery .label{gap:4px}
 nav{justify-content:flex-start;gap:10px 20px}
 .index p{margin-top:12px}
 footer{flex-wrap:wrap}
}
@media print{
 @page{size:340mm 255mm;margin:0}
 body{width:340mm;print-color-adjust:exact;-webkit-print-color-adjust:exact}
 main,.poster{break-after:page;break-inside:avoid;width:340mm;height:254mm;display:flex;flex-direction:column;padding:10mm 13mm 9mm}
 main:last-child{break-after:auto}
 .figures{flex:1}
 figure img{height:153mm}
 footer{margin-top:auto}
 .gallery img{height:47mm}
 .gallery{margin-top:3mm;gap:2mm 7mm}
 .gallery .label{padding:1mm 0}
 .caption p{font-size:16px}
 a{text-decoration:none}
 nav{margin-top:3mm;padding:2mm 0}
}
"""
# Consecutive primary and second views remain together when browsing.
order = {
    "建筑": "citadel watch cathedral garrison inn gatehouse spire twin stable lodge townhouse cottage court-keep island-home market",
    "构筑": "wall-bay curtain lookout wall-corner bridge-return portal loggia span bracket soffit pier footbridge sluice upper-walk water-niche half-link",
    "构件": "hearth-wall bay buttress rose arcade turret crown tall-bay corbel ramp aperture court-arch",
    "室内": "stacks return-stair reading bedchamber council chandelier reception table hearth nave dorm map-room stair-shop",
    "景观": "forecourt tree tree-court orchard cascade rill inlay parterre court-axis turn-inlay field-step orchard-seat cart-bay trail-rest",
}
labels = {"main": "轴测", "section": "水平剖切", "back": "另一侧"}


def gallery(viewdir):
    rows = catalog()
    media = json.loads((viewdir / "images.json").read_text())
    ids = " ".join(order.values()).split()
    require(len(ids) == len(rows) and set(ids) == set(rows) == set(media), "update gallery layout")
    num = {k: f"{j:02d}" for j, k in enumerate(ids, 1)}
    count = sum(len(v["images"]) for v in media.values())
    nav = "".join(
        f'<a href="#group{j}">{name}<small>{len(lst.split()):02d}</small></a>'
        for j, (name, lst) in enumerate(order.items(), 1)
    )

    def thumb(k):
        return f'<a href="#{k}"><img src="views/{k}-main.webp" alt="{escape(rows[k]["title"])}"><div class="label"><span><b>{num[k]}</b>　{escape(rows[k]["title"])}</span><code>{k}</code></div></a>'

    poster = "".join(
        thumb(k)
        for k in [
            "citadel",
            "island-home",
            "wall-corner",
            "market",
            "gatehouse",
            "spire",
            "stair-shop",
            "tree",
            "water-niche",
        ]
    )
    parts = [
        f"""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>石与木 · Minecraft 建筑资产图鉴</title><style>{STYLE}</style>
<body><section class="poster" id="start">
<header><h1>石与木 · 建筑资产图鉴</h1><b>MINECRAFT　/　{len(ids)} MODELS　/　{count} VIEWS</b></header>
<div class="index"><p>从建筑群到街口半阶，按用途选取整栋、局部样段或适配件。各件独立，未附原地形与世界坐标。</p></div>
<nav>{nav}</nav><div class="gallery">{poster}</div>
</section>"""
    ]
    page = 0
    for group, (name, lst) in enumerate(order.items(), 1):
        cards = []
        pending = []
        for k in lst.split():
            r = rows[k]
            require(
                r["kind"] == name
                and r["sha256"] == media[k]["model"] == digest(ROOT / (k + ".npz")),
                k + " source drift",
            )
            for ix, img in enumerate(media[k]["images"]):
                require(digest(viewdir / img["file"]) == img["sha256"], k + " image drift")
                url = "views/" + img["file"]
                role = labels[img["role"]]
                if img["cut"]:
                    role = f"剖视 · 下部 {img['cut']} 格"
                title = escape(r["title"])
                axes = " × ".join(map(str, r["size"]))
                caption = (
                    escape(r["note"])
                    if not ix
                    else "局部锚点 ("
                    + ", ".join(map(str, r["anchor"]))
                    + ")。"
                    + (
                        "剖面只隐藏上部，原件保留其余楼层。"
                        if img["cut"]
                        else "接合面按新场地的支承与净空重新核对。"
                    )
                )
                ident = f'id="{k}"' if not ix else ""
                card = f"""<figure {ident}><a href="{url}"><img src="{url}" alt="{title} · {role}"></a>
    <figcaption class="caption"><div class="label"><h3><b>{num[k]}</b>　{title}</h3><code>{k}</code></div>
    <div class="digits">{role}　 /　{axes}　 /　{r["blocks"]:,} 格 · {r["states"]} 种状态</div>
    <p>{caption}</p></figcaption></figure>"""
                if len(media[k]["images"]) == 1:
                    pending.append(card)
                else:
                    cards.append(card)
        cards += pending
        for i in range(0, len(cards), 2):
            page += 1
            target = f'id="group{group}"' if not i else ""
            parts.append(f"""<main {target}><header><h2><b>{group:02d}</b>　{name}</h2><small>STONE &amp; TIMBER　 /　 {page:02d}</small></header>
   <div class="figures">{"".join(cards[i : i + 2])}</div>
   <footer><span>尺寸顺序 X × Y × Z　·　各图独立缩放　·　离线材质示意，非游戏截图</span><a href="#start">目录 ↑</a></footer></main>""")
    return "".join(parts) + "</body></html>"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", required=True, type=Path, help="folder containing views/")
    args = cli.parse_args()
    (args.out / "index.html").write_text(gallery(args.out / "views"), encoding="utf-8")
