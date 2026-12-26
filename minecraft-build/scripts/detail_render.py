"""Produce approximate material studies directly from the local block arrays."""

import json
import re
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

here = Path(__file__).resolve().parent
colors = {
    "stone_bricks": "7a7a7a",
    "polished_andesite": "848786",
    "stone": "818182",
    "andesite": "868687",
    "tuff_bricks": "666b63",
    "polished_tuff": "626864",
    "chiseled_tuff_bricks": "696d65",
    "chiseled_stone_bricks": "787778",
    "cracked_stone_bricks": "988e7f",
    "mossy_stone_bricks": "8a8961",
    "deepslate_tiles": "343440",
    "deepslate_bricks": "45414b",
    "polished_deepslate": "575464",
    "cobbled_deepslate": "545261",
    "spruce_log": "734223",
    "spruce_planks": "a66532",
    "dark_oak_log": "593422",
    "dark_oak_planks": "6c3e24",
    "dark_oak_fence": "4b3823",
    "spruce_fence": "77482a",
    "calcite": "e7e4dc",
    "red_carpet": "983126",
    "red_wool": "9c302a",
    "red_terracotta": "752421",
    "smooth_stone": "dbcfb3",
    "yellow_terracotta": "d89439",
    "gold_block": "f6d03e",
    "iron_bars": "454237",
    "lantern": "fff09b",
    "white_candle": "fff2d6",
    "iron_chain": "302e34",
    "glass": "c5e1e2",
    "blue_stained_glass": "285694",
    "cyan_stained_glass": "26828e",
    "light_blue_stained_glass": "83c0dc",
    "red_stained_glass": "bb3128",
    "grass_block": "c85d28",
    "lectern": "9d5a28",
    "bookshelf": "824e2e",
    "dark_oak_trapdoor": "6c4127",
    "dirt": "96724c",
    "red_sandstone": "963628",
    "spruce_leaves": "3d6050",
    "azalea_leaves": "668740",
    "spruce_trapdoor": "784633",
    "cherry_leaves": "e9aba9",
    "hay_block": "c68d34",
    "water": "397e97",
    "tuff": "676b64",
    "cobblestone": "998e83",
    "quartz_block": "f1eee3",
    "chiseled_quartz_block": "e4d7b6",
    "quartz_pillar": "ebe2d1",
    "sea_lantern": "d7f0dd",
    "blossom": "df9792",
    "leaf": "758c4e",
    "snow": "fcfcfa",
    "rose": "be493c",
    "trim": "c5a977",
    "moss": "879566",
    "cut": "867d64",
    "verdigris": "52897c",
    "foliage": "6e854a",
    "apple": "9ba754",
    "tip": "adbd74",
    "shadow": "416646",
    "stripped_spruce_log": "90603e",
    "oak_leaves": "6f8e49",
    "red_poplar_leaves": "954736",
    "poplar_log": "79573e",
    "orange_poplar_leaves": "ba6322",
    "ochre_froglight": "f8efc2",
    "azalea_leaves_flowered": "72984b",
    "birch_leaves": "79a05d",
    "waxed_oxidized_cut_copper": "488975",
    "waxed_exposed_cut_copper": "b7795d",
    "barrel": "886441",
    "ladder": "7c512c",
    "cartography_table": "8b5e3c",
    "crafting_table": "7e5332",
    "bed": "a93725",
    "target": "ce8b64",
    "anvil": "575657",
    "stonecutter_block": "928982",
    "smithing_table": "523933",
    "fletching_table": "b09b72",
    "grindstone": "787878",
    "smoker": "544239",
    "furnace": "534f4b",
    "blast_furnace": "3e3a34",
    "enchanting_table": "163432",
    "waxed_copper_lantern": "ffc07a",
    "mossy_cobblestone": "707761",
    "birch_log": "c1bcaa",
    "red_tulip": "9b9383",
    "cornflower": "9b9383",
    "azure_bluet": "fffcf2",
    "dripstone_block": "9b9383",
    "oxeye_daisy": "f3e8cd",
    "yellow_poplar_leaves": "bb8428",
    "flowing_water": "5da9c5",
    "copper_block": "b96a3d",
    "cut_copper": "ac653f",
    "light_gray_wool": "96948e",
    "heavy_core": "755f4e",
    "end_rod": "fff6cb",
    "stone_brick": "aaa392",
    "waxed_cut_copper": "ae6034",
    "moss_block": "67853a",
    "oak_log": "705334",
    "dark_prismarine": "315855",
    "stripped_pale_oak_wood": "dfd8c5",
    "stripped_pale_oak_log": "eae7d8",
    "pale_oak": "e6e1d3",
    "pale_oak_planks": "e3dece",
    "pale_oak_fence": "ebe6d9",
    "pale_oak_leaves": "a5aaa3",
    "white_stained_glass": "bfd8cf",
    "white_wool": "f6f8ef",
    "white_concrete": "e6e5e0",
    "pale_moss_block": "8b9480",
    "pale_oak_log": "918c7b",
    "quartz": "f1eee3",
    "polished_diorite": "c1c1c3",
    "smooth_quartz": "ede7d6",
    "white_tulip": "f7f5ea",
    "lily_of_the_valley": "f6f7ed",
    "copper_grate": "976342",
    "diorite": "c5c6b7",
    "glow_lichen": "7a9670",
    "copper_ore": "977556",
    "coarse_dirt": "865837",
    "stripped_dark_oak_log": "633926",
    "gravel": "908477",
    "iron_ore": "997766",
    "coal_ore": "726d64",
    "emerald_ore": "779489",
    "poppy": "bd503a",
    "short_grass": "759332",
    "fern": "789944",
    "cherry_log": "633a49",
    "chest": "946433",
    "vine": "62843f",
    "torch": "fcc467",
    "oak_planks": "ab7f53",
    "oak_fence": "926842",
    "iron_door": "e2e0d9",
    "chiseled_bookshelf": "774325",
    "red_banner": "963434",
    "white_banner": "ab4638",
    "blue_wool": "456499",
    "spruce_hanging_sign": "845431",
    "granite": "a67a68",
    "leaf_litter": "796f38",
    "red_shrub": "99513a",
    "shelf_mushroom": "b58967",
    "brown_mushroom": "845239",
    "sand": "d5c596",
    "clay": "a2a3ae",
    "lapis_ore": "676b7b",
    "infested_stone": "89857e",
    "smooth_sandstone": "d8bf98",
    "pointed_dripstone": "938773",
    "snow_layer": "e3edf2",
    "tall_grass": "78934f",
    "lava": "e76629",
    "stripped_oak_log": "ad895c",
    "dark_oak_button": "543922",
    "exposed_cut_copper": "947a57",
    "white_terracotta": "d2b2a1",
    "trapdoor": "95704e",
    "mob_spawner": "27303b",
    "bee_nest": "b3894e",
    "waxed_copper_grate": "98734c",
    "oxidized_copper_golem_statue": "56a292",
    "weathered_cut_copper": "669486",
    "oxidized_cut_copper": "a37f66",
    "black_stained_glass": "46545a",
    "diorite_wall": "c4c4bf",
    "waxed_chiseled_copper": "b8654a",
    "waxed_exposed_chiseled_copper": "9b7765",
    "waxed_exposed_copper_grate": "a27e69",
    "cut_sandstone": "ddd2a5",
    "chiseled_sandstone": "dcd1a3",
    "iron_block": "deded6",
    "light_gray_stained_glass": "90acb2",
    "polished_diorite_stairs": "c2c2bd",
    "polished_diorite_slab": "c2c2bd",
}
S, D, B, T, Q, L, O = (
    "stone_bricks",
    "dark_oak_planks",
    "spruce_planks",
    "tuff_bricks",
    "smooth_quartz",
    "lantern",
    "ochre_froglight",
)


def name(b):
    return b.split(" ")[0]


colors.update(
    iron_bars="565357",
    red_carpet="932f25",
    spruce_trapdoor="866039",
    dark_oak_trapdoor="50341e",
    jungle_leaves="737235",
    prismarine_bricks="62a493",
    dark_oak_log="493622",
    spruce_log="53412e",
    stripped_spruce_log="987041",
    stripped_dark_oak_log="63472d",
    spruce_planks="987042",
    dark_oak_planks="4b3525",
    spruce_fence="785631",
    quartz_bricks="e5e1d8",
    black_concrete="26282e",
    light_gray_concrete="8e8c86",
    waxed_weathered_cut_copper="638579",
    gray_concrete="43454a",
    gray_carpet="484b50",
    blue_carpet="3a4378",
    cyan_carpet="26656a",
    brown_carpet="623f29",
    white_carpet="e6e6df",
    brown_terracotta="553932",
    copper_grate="a66d41",
    copper_bulb="a3693e",
    iron_block="bebfc0",
    chain="515359",
    bell="cea02f",
    iron_trapdoor="ababab",
    spruce_shelf="674729",
    loom="996b44",
    cauldron="4e4e52",
    brewing_stand="6f5747",
    end_rod="f7edbb",
    bone_block="ded6c2",
    light_gray_carpet="97958e",
    yellow_carpet="bd8d27",
    black_carpet="2b2526",
    brown_wool="64432d",
    red_nether_bricks="541e1b",
    soul_lantern="7edddd",
    blue_wool="394181",
    orange_carpet="cf6d20",
    spruce_button="895e34",
    iron_block2="dddada",
    polished_deepslate="505058",
)
aliases = {
    "stone_brick": S,
    "dark_oak": D,
    "spruce": B,
    "tuff_brick": T,
    "deepslate_tile": "deepslate_tiles",
    "deepslate_brick": "deepslate_bricks",
    "quartz": Q,
    "cobbled_deepslate": "polished_deepslate",
    "oak": "oak_planks",
}
dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
colors.update(
    spruce_leaves="395646",
    pale_oak_leaves="b8beb5",
    stripped_pale_oak_wood="dbd7c6",
    white_wool="eeeae4",
    pale_oak="dfcfb4",
    iron_chain="333130",
    hay_block="bf953f",
    red_wool="8b3528",
    diorite="b8b8b7",
    pale_oak_fence="ded5cc",
    spruce_button="5d4228",
    campfire="985d29",
    glass="a9cad2",
    dark_oak_button="543820",
    blue_stained_glass_pane="426491",
    light_blue_stained_glass_pane="77b8dc",
    cyan_stained_glass_pane="458fa5",
    red_stained_glass_pane="a2463f",
    smoker="565053",
    target="c68668",
    anvil="484849",
    azalea_leaves="568346",
    azalea_leaves_flowered="74944f",
    iron_chain_alt="595254",
    white_candle="e6d9cd",
    calcite="d8d6d1",
)


def writegeo(folder, g, pp):
    geo = folder / "scene.geo"
    colors.update(
        water="318d94",
        flowing_water="39a9b5",
        glass_pane="9ecbd8",
        bricks="8e5039",
        brick_block="8e5039",
        chiseled_tuff="656b65",
        dark_oak_door="6d482b",
        farmland="835f37",
        lime_terracotta="849445",
        beehive="bd883c",
    )

    def field(x, y, z):
        if 0 <= x < g.shape[0] and 0 <= y < g.shape[1] and 0 <= z < g.shape[2]:
            return pp[g[x, y, z]]
        return ""

    full = np.array(
        [
            bool(
                m
                and not any(
                    x in m
                    for x in (
                        "stairs",
                        "slab",
                        "bars",
                        "grate",
                        "wall",
                        "fence",
                        "door",
                        "lantern",
                        "chain",
                        "carpet",
                        "glass",
                        "water",
                        "candle",
                        "leaves",
                        "ladder",
                        "bed",
                        "button",
                        "lichen",
                        "tulip",
                        "flower",
                        "poppy",
                    )
                )
            )
            for m in pp
        ]
    )[g]
    hidden = full.copy()
    for i in range(3):
        for d in (-1, 1):
            hidden &= np.roll(full, d, i)
    sel = np.argwhere((g != 0) & ~hidden).tolist()
    missing = Counter()
    with geo.open("w") as wr:

        def part(a, b, c, d, e, f, co, tex=0):
            wr.write(f"{x} {y} {z} {a} {b} {c} {d} {e} {f} {co} {tex}\n")

        for x, y, z in sel:
            m = pp[g[x, y, z]]
            n = name(m)
            if n in (
                "red_tulip",
                "white_tulip",
                "poppy",
                "oxeye_daisy",
                "azure_bluet",
                "cornflower",
            ):
                part(0.46, 0, 0.46, 0.54, 0.56, 0.54, "5d7d36")
                part(
                    0.31,
                    0.43,
                    0.31,
                    0.69,
                    0.78,
                    0.69,
                    "bd3a30" if n in ("red_tulip", "poppy") else "fff8df",
                )
                continue
            if n in (
                "poppy",
                "petals",
                "wildflowers",
                "glow_lichen",
                "vine",
                "reeds",
                "fern",
                "oxeye_daisy",
                "azure_bluet",
                "red_tulip",
                "white_tulip",
            ):
                continue
            b = re.sub("_(stairs|slab|wall)$", "", n)
            b = aliases.get(b, b)
            co = colors.get(b)
            if not co:
                missing[b] += 1
                co = "817668"
            tex = (
                8
                if "chiseled" in b
                else 1
                if "bricks" in b
                else 3
                if "log" in b
                else 4
                if "planks" in b
                else 5
                if "glass" in b
                else 6
                if b in (L, O, "sea_lantern")
                else 0
            )
            if n.endswith("_stairs"):
                d = int(re.search('direction"=(.)', m)[1])
                iv = "true" in m
                part(0, 0.5 * iv, 0, 1, 0.5 + 0.5 * iv, 1, co, tex)
                part(
                    0.5 * (d == 0),
                    0.5 * (not iv),
                    0.5 * (d == 2),
                    1 - 0.5 * (d == 1),
                    1 - 0.5 * iv,
                    1 - 0.5 * (d == 3),
                    co,
                    tex,
                )
            elif n.endswith("_slab"):
                part(0, 0.5 * ("top" in m), 0, 1, 1 - 0.5 * ("bottom" in m), 1, co, tex)
            elif n.endswith(("_wall", "_fence")) or n == "iron_bars":
                f = n.endswith("_fence")
                w = 0.12 if f else 0.25 if n != "iron_bars" else 0.055
                part(0.5 - w, 0, 0.5 - w, 0.5 + w, 1, 0.5 + w, co, 3 if f else 0)
                for dx, dz in dirs:
                    if not field(x + dx, y, z + dz):
                        continue
                    if n == "iron_bars":
                        part(
                            0.5 + 0.25 * dx - 0.03,
                            0,
                            0.5 + 0.25 * dz - 0.03,
                            0.5 + 0.25 * dx + 0.03,
                            1,
                            0.5 + 0.25 * dz + 0.03,
                            co,
                        )
                    for bot, top in (
                        [(0.36, 0.53), (0.75, 0.91)]
                        if f
                        else [(0.0, 0.08), (0.92, 1)]
                        if n == "iron_bars"
                        else [(0.03, 0.9)]
                    ):
                        q = w * 0.7
                        part(
                            0.5 - q if not dx else min(0.5, 0.5 + 0.5 * dx),
                            bot,
                            0.5 - q if not dz else min(0.5, 0.5 + 0.5 * dz),
                            0.5 + q if not dx else max(0.5, 0.5 + 0.5 * dx),
                            top,
                            0.5 + q if not dz else max(0.5, 0.5 + 0.5 * dz),
                            co,
                        )
            elif n in ("lantern", "soul_lantern"):
                shift = 0 if "true" in m or not field(x, y - 1, z) else -0.1
                part(0.285, 0.18 + shift, 0.285, 0.715, 0.69 + shift, 0.715, co, 6)
                for v in (0.1, 0.69):
                    part(0.24, v + shift, 0.24, 0.76, v + 0.1 + shift, 0.76, "352e2d")
                part(0.4, 0.79 + shift, 0.4, 0.6, 1 + shift, 0.6, "363434")
            elif n in ("iron_chain", "chain"):
                part(0.445, 0, 0.445, 0.555, 1, 0.555, "383534")
            elif n.endswith("_candle"):
                a = re.search('"candles"=(.)', m)
                count = (int(a[1]) if a else 0) + 1
                for i, (u, v, h) in enumerate(
                    [(0.3, 0.45, 0.55), (0.62, 0.46, 0.35), (0.53, 0.72, 0.46), (0.3, 0.71, 0.28)][
                        :count
                    ]
                ):
                    part(u, 0, v, u + 0.135, h, v + 0.135, co)
                    part(u + 0.02, h, v + 0.02, u + 0.106, h + 0.134, v + 0.106, "ffe291", 6)
            elif n == "lectern":
                part(0.04, 0, 0.04, 0.96, 0.13, 0.96, co, 4)
                part(0.28, 0.13, 0.29, 0.72, 0.76, 0.71, co)
                part(0.04, 0.76, 0.06, 0.96, 0.99, 0.94, co, 4)
            elif n == "ladder":
                v = 2
                for a, c in ((0.1, 0.23), (0.77, 0.9)):
                    if v in (2, 3):
                        part(a, 0, 0.86 if v == 2 else 0, c, 1, 1 if v == 2 else 0.14, co)
                    else:
                        part(0.86 if v == 4 else 0, 0, a, 1 if v == 4 else 0.14, 1, c, co)
                for i in range(4):
                    if v in (2, 3):
                        part(
                            0.23,
                            i / 4 + 0.04,
                            0.86 if v == 2 else 0,
                            0.77,
                            i / 4 + 0.13,
                            1 if v == 2 else 0.14,
                            co,
                        )
                    else:
                        part(
                            0.86 if v == 4 else 0,
                            i / 4 + 0.04,
                            0.23,
                            1 if v == 4 else 0.14,
                            i / 4 + 0.13,
                            0.77,
                            co,
                        )
            elif n.endswith("trapdoor"):
                if 'open_bit"=true' in m:
                    d = int(re.search('direction"=(.)', m)[1])
                    part(
                        0.81 if d == 1 else 0,
                        0,
                        0.81 if d == 3 else 0,
                        0.19 if d == 0 else 1,
                        1,
                        0.19 if d == 2 else 1,
                        co,
                        4,
                    )
                else:
                    h = 0.8125 if 'upside_down_bit"=true' in m else 0
                    part(0, h, 0, 1, h + 0.1875, 1, co, 4)
            elif n.endswith("_carpet"):
                part(0, 0, 0, 1, 0.0625, 1, co)
            elif n == "dark_oak_door":
                if '"east"' in m or '"west"' in m:
                    part(0.4, 0, 0, 0.58, 1, 1, co, 4)
                else:
                    part(0, 0, 0.4, 1, 1, 0.58, co, 4)
            elif n == "bed":
                hdr = 'head_piece_bit"=true' in m
                part(0, 0.24, 0, 1, 0.56, 1, "e4e0ce" if hdr else "a73a30")
                part(0.12, 0, 0.12, 0.88, 0.24, 0.88, "6f513d")
            elif n == "bookshelf":
                part(0.01, 0, 0.01, 0.99, 1, 0.99, "402a1f")
                for v in [0, 0.47, 0.93]:
                    part(0, v, 0, 1, v + 0.07, 1, "97663a", 4)
                for i in range(6):
                    for j in (0, 1):
                        c = ["7d443b", "4d614e", "975d32", "445168", "974535", "b7894e"][
                            (i + 2 * j + x + z) % 6
                        ]
                        ll = 0.04 + i * 0.155
                        b0 = 0.07 + j * 0.47
                        part(ll, b0, 0, ll + 0.14, b0 + 0.36, 1, c)
                        part(0, b0, ll, 1, b0 + 0.36, ll + 0.14, c)
            elif n == "barrel":
                part(0.002, 0, 0.002, 0.998, 1, 0.998, "815631", 4)
                for sy in (0.14, 0.78):
                    part(0, sy, 0, 1, sy + 0.08, 1, "49433b")
            elif n in (
                "crafting_table",
                "cartography_table",
                "smithing_table",
                "loom",
                "fletching_table",
            ):
                # Indicative trim and worktops, not extra placeable objects.
                work, side, cap = {
                    "cartography_table": ("a08a69", "47332a", "dbc59b"),
                    "smithing_table": ("532d28", "292b30", "47454a"),
                    "loom": ("ac8053", "865931", "b69773"),
                    "fletching_table": ("cfb27d", "80542d", "dbc69f"),
                    "crafting_table": ("a87545", "563926", "9a5635"),
                }[n]
                part(0.006, 0, 0.006, 0.994, 0.87, 0.994, work, 4)
                part(0, 0.87, 0, 1, 0.997, 1, cap, 4)
                for a in (0, 0.89):
                    for b in (0, 0.89):
                        part(a, 0, b, a + 0.11, 0.87, b + 0.11, side, 3)
                if n == "cartography_table":
                    part(0.15, 0.997, 0.16, 0.86, 1, 0.74, "ecd9ae")
                    part(0.4, 0.999, 0.25, 0.68, 1, 0.5, "778772")
                if n == "crafting_table":
                    for a in (0.12, 0.36, 0.60, 0.84):
                        part(a, 0.997, 0.09, a + 0.045, 1, 0.9, side)
                        part(0.1, 0.997, a, 0.9, 1, a + 0.045, side)
                if n == "smithing_table":
                    for j in (0.14, 0.69):
                        part(0, j, 0, 1, j + 0.09, 1, "29252b")
                if n == "loom":
                    for i in range(6):
                        part(0.15 + 0.12 * i, 0.20, 0, 0.2 + 0.12 * i, 0.79, 1, "c1a689")
                if n == "fletching_table":
                    for i in range(3):
                        d = 0.19 + 0.09 * i
                        part(
                            d,
                            d,
                            0.002 - i * 0.001,
                            1 - d,
                            1 - d,
                            0.998 + i * 0.001,
                            "963828" if i != 1 else "e8dec3",
                        )
            elif n == "anvil":
                part(0.13, 0, 0.15, 0.87, 0.24, 0.85, "464447")
                part(0.28, 0.24, 0.33, 0.72, 0.65, 0.67, "38363a")
                part(0, 0.65, 0.18, 1, 1, 0.82, "484749")
            elif n == "bell":
                part(0.4, 0.65, 0.4, 0.6, 1, 0.6, "504238")
                part(0.23, 0.25, 0.23, 0.77, 0.7, 0.77, co)
                part(0.13, 0.1, 0.13, 0.87, 0.27, 0.87, co)
            elif n.endswith("_grate"):
                for i in (0, 0.31, 0.61, 0.9):
                    part(i, 0, 0, i + 0.10, 1, 1, co)
                    part(0, 0, i, 1, 1, i + 0.1, co)
            else:
                part(0, 0, 0, 1, 1, 1, co, tex)
    if missing:
        print("approximate colors", missing)
    return geo


def compile_engine(directory):
    engine = directory / "ray"
    subprocess.run(
        ["c++", "-O3", "-pthread", "-std=c++17", str(here / "detail_ray.cc"), "-o", str(engine)],
        check=True,
    )
    return engine


def render(engine, path, view, width=1120, height=900, aa=2, cut=None):
    with tempfile.TemporaryDirectory() as td, np.load(path, allow_pickle=False) as data:
        folder = Path(td)
        grid = data["blocks"]
        g = np.pad(grid if cut is None else grid[:, :cut, :], 1)
        if max(g.shape) > 112:
            raise ValueError("outside preview volume")
        geo = writegeo(folder, g, data["palette"].tolist())
        az, el = view
        a, b = np.radians(view)
        axes = np.array(
            [
                [np.cos(a), 0, -np.sin(a)],
                [-np.sin(a) * np.sin(b), np.cos(b), -np.cos(a) * np.sin(b)],
                [np.sin(a) * np.cos(b), np.sin(b), np.cos(a) * np.cos(b)],
            ]
        )
        points = (np.argwhere(g) + 0.5) @ axes.T
        span = np.ptp(points, axis=0) + np.abs(axes).sum(1)
        scale = 0.925 * min(width / span[0], height / span[1])
        target = ((points.min(0) + points.max(0)) / 2) @ axes
        ppm = folder / "image.ppm"
        subprocess.run(
            [
                str(engine),
                str(geo),
                str(ppm),
                *map(str, [width, height, az, el, scale, aa, *target]),
            ],
            check=True,
        )
        with Image.open(ppm) as im:
            return im.copy()


def build(output, only=None):
    import hashlib

    base = here.parent / "assets" / "details"
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    output.mkdir(parents=True, exist_ok=True)
    manifest = output / "images.json"
    records = json.loads(manifest.read_text()) if only and manifest.exists() else {}
    rows = json.loads((base / "catalog.json").read_text())
    if only and not set(only) <= {r["id"] for r in rows}:
        raise ValueError("unknown asset")
    cuts = {
        "citadel": 18,
        "court-keep": 20,
        "lookout": 18,
        "inn": 10,
        "cathedral": 12,
        "garrison": 14,
        "gatehouse": 27,
        "spire": 35,
        "watch": 19,
        "twin": 23,
        "stable": 4,
        "lodge": 7,
        "island-home": 5,
    }
    with tempfile.TemporaryDirectory() as td:
        exe = compile_engine(Path(td))
        for r in rows:
            k = r["id"]
            if only and k not in only:
                continue
            path = base / (k + ".npz")
            if digest(path) != r["sha256"]:
                raise ValueError(k + " model changed")
            angles = [("main", r["view"], None)]
            if k in cuts:
                angles.append(("section", [r["view"][0], 53], cuts[k]))
            elif k in (
                "court-arch",
                "stair-shop",
                "upper-walk",
                "market",
                "water-niche",
                "trail-rest",
                "span",
                "curtain",
                "buttress",
                "corbel",
                "return-stair",
                "wall-corner",
                "bridge-return",
                "wall-bay",
                "sluice",
                "hearth-wall",
                "stacks",
                "loggia",
                "bay",
                "portal",
                "tree",
                "turret",
            ):
                angles.append(("back", [(r["view"][0] + 153) % 360, 28], None))
            item = {"model": r["sha256"], "images": []}
            for label, view, y in angles:
                file = output / (k + "-" + label + ".webp")
                w, h = (
                    (1560, 1320)
                    if r["kind"] == "建筑" or k in ("tree", "span", "wall-corner")
                    else (1152, 912)
                )
                im = render(exe, path, view, w, h, 2, y)
                im.save(file, format="WEBP", quality=94, method=4)
                item["images"].append(
                    {
                        "file": file.name,
                        "sha256": digest(file),
                        "view": view,
                        "cut": y,
                        "role": label,
                    }
                )
            records[k] = item
            print(k, len(item["images"]), flush=True)
    manifest.write_text(json.dumps(records, indent=2) + "\n")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--only", nargs="+")
    args = p.parse_args()
    build(args.out, args.only)
