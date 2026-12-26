"""Draw an axonometric catalogue or one compiled blueprint. Requires Pillow; no texture pack."""

import argparse
import re
import sys
from math import ceil
from pathlib import Path

from kit import ASSETS, compile_plan, library, read, shape, solo
from PIL import Image, ImageDraw, ImageFont

COLORS = {
    "base": "98938b",
    "trim": "c1bdb1",
    "rock": "827d77",
    "light": "fff5de",
    "wall": "ede0c9",
    "beam": "84532d",
    "plank": "b17c42",
    "roof": "434652",
    "edge": "573822",
    "glass": "98c7d6",
    "tint": "539fc4",
    "accent": "ba613b",
    "shelf": "874835",
    "lamp": "ffba3d",
    "leaves": "49805a",
    "bloom": "87a454",
    "cloth": "fff8ed",
    "inlay": "397e86",
    "tool": "784624",
    "water": "439fba",
}
VARIANTS = {
    "coastal": {
        "base": "e1c593",
        "trim": "f1dfbf",
        "rock": "b59a6c",
        "plank": "c39563",
        "beam": "947249",
        "roof": "428b83",
        "wall": "faf8ed",
        "inlay": "344b88",
    },
    "metro": {
        "base": "b2b0ad",
        "trim": "d1d1c9",
        "rock": "90979b",
        "edge": "494951",
        "beam": "543b2c",
        "plank": "deb978",
        "roof": "37393f",
        "wall": "f7f7f6",
        "glass": "a3bdc6",
        "tint": "5c7d89",
        "accent": "8b9798",
        "inlay": "89887e",
    },
}
ALIASES = {
    "cap": "base",
    "stair": "base",
    "desk": "edge",
    "half": "plank",
    "woodstair": "plank",
    "tile": "roof",
    "crest": "roof",
}
BG = "#f7f6f1"
INK = "#203936"
SWATCHES = {
    "terracotta": "a15c42",
    "bricks": "985745",
    "red_terracotta": "923f31",
    "white_concrete": "e9e9e6",
    "white_terracotta": "dfc5ae",
    "calcite": "f0efea",
    "black_concrete": "22212a",
    "quartz_block": "eee8dd",
    "sandstone": "e1c593",
    "stone_bricks": "98938b",
    "polished_andesite": "c1bdb1",
    "spruce_planks": "ab7941",
    "oak_planks": "bc985f",
    "birch_planks": "d6bd83",
    "dark_oak_planks": "533521",
}


def render(draw, plan, rect, reverse=False, swatches=None):
    colors = COLORS | VARIANTS.get(plan["theme"], {})
    overrides = SWATCHES | (swatches or {})
    for role, block in plan.get("materials", {}).items():
        if block in overrides:
            colors[role] = overrides[block]
        else:
            print(f"No swatch for {block}; using diagram colour for {role}", file=sys.stderr)
    voxels = {}
    for x, y, z, t in plan["blocks"]:
        role = t.split(":")[0]
        color = bytes.fromhex(colors[role if role in colors else ALIASES[role]])
        for i, j, k in shape(t):
            if role == "cloth" and j:
                continue
            a, c = 2 * x + i, 2 * z + k
            p = (-a - 1, 2 * y + j, -c - 1) if reverse else (a, 2 * y + j, c)
            voxels[p] = (color, (x, y, z))

    def iso(x, y, z):
        return x + 0.65 * z, 0.2665 * x - 0.41 * z - y

    xs, ys = zip(*(iso(*p) for p in voxels))
    x0, y0, w, h = rect
    width = max(xs) - min(xs) + 1.65
    height = max(ys) - min(ys) + 1.6765
    k = min(w / width, h / height)
    ox = x0 + (w - width * k) / 2 - min(xs) * k
    oy = y0 + (h - height * k) / 2 - (min(ys) - 1.41) * k

    def point(p):
        a, b = iso(*p)
        return round(ox + k * a), round(oy + k * b)

    faces = [
        ((1, 0, 0), 0.70, [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]),
        ((0, 0, -1), 0.90, [(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)]),
        ((0, 1, 0), 1.09, [(0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)]),
    ]
    for x, y, z in sorted(voxels, key=lambda p: p[0] + p[1] - p[2]):
        color, src = voxels[x, y, z]
        jitter = 1 + (((src[0] * 31 + src[2] * 17 + src[1] * 23) % 7) - 3) * 0.016
        for (u, v, r), shade, poly in faces:
            if (x + u, y + v, z + r) in voxels:
                continue
            pts = [point((x + i, y + j, z + l)) for i, j, l in poly]
            tone = tuple(min(255, round(c * shade * jitter)) for c in color)
            draw.polygon(pts, fill=tone)
            for i, (a, b) in enumerate(zip(poly, poly[1:] + poly[:1])):
                # Draw block boundaries, not the internal half-cell grid.
                if any(
                    a[j] == b[j] and (x_y_z + a[j]) % 2 == 0 and not (u, v, r)[j]
                    for j, x_y_z in enumerate((x, y, z))
                ):
                    draw.line([pts[i], pts[(i + 1) % 4]], fill=tuple(int(c * 0.86) for c in tone))


def font(size):
    for name in ("DejaVuSans.ttf", "Arial.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def atlas(single=None, theme="highland", swatches=None):
    if single:
        sheet = Image.new("RGB", (2200, 1060), BG)
        d = ImageDraw.Draw(sheet)
        for i in range(2):
            render(d, single, (50 + 1100 * i, 50, 1000, 900), bool(i), swatches)
            d.text(
                (50 + 1100 * i, 980),
                ("NE / +X -Z" if not i else "SW / -X +Z"),
                fill=INK,
                font=font(28),
            )
        return sheet
    items = [(p.stem, compile_plan(read(p))) for p in sorted((ASSETS / "scenes").glob("*.json"))]
    items.extend((k, compile_plan(solo(k, theme))) for k in library())
    n = 3
    sheet = Image.new("RGB", (n * 590 + 80, 160 + ceil(len(items) / n) * 430), BG)
    d = ImageDraw.Draw(sheet)
    d.text((45, 32), "MINECRAFT    /    VOXEL KIT", fill=INK, font=font(45))
    d.text(
        (47, 98),
        "Assemblies and parts    /    X, Y, Z extents in blocks    /    Diagram colours only",
        fill="#496461",
        font=font(24),
    )
    for j, (key, plan) in enumerate(items):
        x, y = 40 + (j % n) * 590, 160 + (j // n) * 430
        d.line((x, y, x + 558, y), fill="#b1bdb7", width=2)
        d.text((x + 4, y + 12), f"{j + 1:02}   {key}", fill=INK, font=font(28))
        axes = list(zip(*plan["blocks"]))[:3]
        dims = " x ".join(str(max(a) - min(a) + 1) for a in axes)
        d.text((x + 347, y + 18), dims, fill="#526b67", font=font(21))
        render(d, plan, (x + 20, y + 65, 520, 325), key in ("counter", "library", "promenade"))
    return sheet


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--plan", type=Path)
    p.add_argument("--swatches", type=Path, help="Block name to six-digit RGB; use with --plan")
    p.add_argument("--palette", default="highland")
    args = p.parse_args()
    colors = read(args.swatches) if args.swatches else {}
    if args.swatches and (
        not args.plan
        or not isinstance(colors, dict)
        or not all(
            isinstance(v, str) and re.fullmatch("[0-9A-Fa-f]{6}", v) for v in colors.values()
        )
    ):
        p.error("--swatches requires --plan and a map of block names to six-digit RGB strings")
    sheet = atlas(read(args.plan) if args.plan else None, args.palette, colors)
    with args.out.open("xb") as f:
        sheet.save(f, "PNG")
