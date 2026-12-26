"""Audit reachable floor profiles and boxed-in fixtures on a pinned offline NPZ."""
import argparse
import json
from pathlib import Path
import sys
import zipfile

import numpy as np

from preflight import load, require


STEPS = ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0))
# Conservative positive list. Glass panes, stairs, grates, plants and unknown
# custom models must not be treated as full cubes sealing an access face.
CUBES = {"stone", "grass_block", "dirt", "coarse_dirt", "granite", "tuff", "andesite",
         "polished_andesite", "polished_diorite", "cobblestone", "mossy_cobblestone",
         "polished_tuff", "polished_deepslate", "gravel", "hay_block", "quartz_block",
         "chiseled_quartz_block", "ochre_froglight", "waxed_exposed_chiseled_copper",
         "waxed_weathered_cut_copper", "waxed_exposed_cut_copper", "waxed_oxidized_cut_copper",
         "barrel", "bookshelf", "crafting_table", "furnace", "smoker", "smooth_stone",
         "chiseled_stone_bricks", "moss_block", "smooth_quartz", "clay", "calcite"}
CONTAINERS = {"barrel", "chest", "trapped_chest", "smoker", "furnace", "blast_furnace"}
FLORA = {"petals", "pink_petals", "poppy", "azure_bluet", "oxeye_daisy", "cornflower",
         "fern", "wildflowers", "short_grass"}


def shift(p, direction, rise=0):
    x, y, z = p
    dx, dy, dz = STEPS[direction]
    return x + dx, y + dy + rise, z + dz


def full_cube(s):
    return s in CUBES or s.endswith(("_bricks", "_planks", "_log", "_wood",
                                     "_concrete", "_terracotta"))


def fixtures(a):
    names = [s.partition(" ")[0] for s in a["palette"]]
    solid = np.array([full_cube(s) for s in names])
    which = np.array([s in CONTAINERS | FLORA or s.endswith(("_tulip", "_leaves")) for s in names])
    block, known = a["blocks"], a["surveyed"]
    candidates = np.argwhere(which[block] & known)
    complete = np.ones(len(candidates), dtype=bool)
    sealed = complete.copy()
    for delta in STEPS:
        q = candidates + delta
        valid = ((q >= 0) & (q < block.shape)).all(axis=1)
        idx = tuple(q[valid].T)
        complete &= valid
        complete[valid] &= known[idx]
        sealed[valid] &= solid[block[idx]]
    items = []
    for row in candidates[complete & sealed]:
        i = tuple(row)
        name = names[block[i]]
        items.append({"xyz": (row + a["origin"]).tolist(), "block": name,
                      "category": "container" if name in CONTAINERS else "vegetation",
                      "center_changed": bool(a["changed"][i])})
    return {"examined": len(candidates), "unknown_boundary": int((~complete).sum()),
            "sealed": items}


def profiles(heights):
    """H is twice the stand surface, not a voxel index. Never collapse multiple floors."""
    def neighbor(p, direction):
        matches = [q for dy in (0, -1, 1)
                   if (q := shift(p, direction, dy)) in heights]
        return matches[0] if len(matches) == 1 else None

    extrema, runs = [], []
    complete = 0
    for p, h in sorted(heights.items()):
        neighbors = [neighbor(p, i) for i in range(4)]
        if None not in neighbors:
            complete += 1
            delta = [heights[q] - h for q in neighbors]
            if min(delta) > 0 or max(delta) < 0:
                extrema.append({"xyz": p, "H": h, "delta_H": delta,
                                "kind": "dip" if min(delta) > 0 else "peak"})
        for direction in (0, 2):
            q = neighbors[direction]
            if q is None or abs(heights[q] - h) != 1:
                continue
            back = neighbors[direction ^ 1]
            if back is not None and heights[back] == heights[q]:
                continue
            # A normal slope is monotone. Only report repeated A-B-A-B-A runs.
            pair = (h, heights[q])
            line = [p, q]
            while True:
                nxt = neighbor(line[-1], direction)
                if nxt is None or heights[nxt] != pair[len(line) % 2]:
                    break
                line.append(nxt)
            if len(line) >= 5:
                runs.append({"start": p, "end": line[-1], "length": len(line),
                             "axis": "X" if direction == 0 else "Z", "H": pair})
    return {"flat_samples": len(heights), "four_neighbors": complete,
            "extrema": extrema, "alternating": runs}


def analyze(a, digest, manifest):
    require(manifest["model_sha256"] == digest, "walk does not belong to this model")
    raw = manifest["floor_xyz"]
    require(isinstance(raw, list) and raw, "missing floor_xyz")
    offsets = a["origin"].tolist()
    shape = a["blocks"].shape
    heights = {}
    seen = set()
    stairs, unresolved, unsupported = 0, [], []
    for row in raw:
        require(isinstance(row, list) and len(row) == 3 and all(type(t) is int for t in row),
                "expected integer supporting XYZ")
        p = tuple(row)
        require(p not in seen, "duplicate walk node")
        seen.add(p)
        idx = tuple(v - start for v, start in zip(p, offsets))
        require(all(0 <= v < size for v, size in zip(idx, shape)), f"outside grid: {p}")
        require(a["surveyed"][idx] and a["blocks"][idx] != 0, f"unknown or air floor: {p}")
        token = a["palette"][a["blocks"][idx]]
        name = token.partition(" ")[0]
        if name.endswith("_stairs"):
            stairs += 1
            continue
        bottom = False
        if name.endswith("_double_slab") or full_cube(name) or name == "waxed_copper_grate":
            pass
        elif name.endswith("_slab"):
            bottom = '"minecraft:vertical_half"="bottom"' in token
            if bottom == ('"minecraft:vertical_half"="top"' in token):
                unresolved.append(p)
                continue
        else:
            unsupported.append({"xyz": p, "token": str(token)})
            continue
        heights[p] = 2 * (p[1] + 1) - int(bottom)
    return {"model_sha256": digest, "walk_nodes": len(seen), "excluded_stairs": stairs,
            "unresolved_slabs": unresolved, "unsupported_floors": unsupported,
            **profiles(heights), "fixtures": fixtures(a)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("walk", type=Path, help="JSON with model_sha256 and floor_xyz of reachable cells")
    args = parser.parse_args()
    try:
        report = analyze(*load(args.model), json.loads(args.walk.read_text(encoding="utf-8")))
    except (OSError, EOFError, KeyError, TypeError, ValueError, zipfile.BadZipFile) as exc:
        print(json.dumps({"invalid": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False))
    return int(bool(report["unresolved_slabs"] or report["unsupported_floors"]
                    or report["extrema"] or report["alternating"]
                    or report["fixtures"]["sealed"] or report["fixtures"]["unknown_boundary"]))


if __name__ == "__main__":
    sys.exit(main())
