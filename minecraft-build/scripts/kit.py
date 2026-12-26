"""Compile reusable local voxel parts, never connect to or edit a world. Python 3.9+."""

import argparse
import json
import re
import sys
from collections import Counter, deque
from itertools import product
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
DIR = {"N": (0, 0, -1), "E": (1, 0, 0), "S": (0, 0, 1), "W": (-1, 0, 0)}
UP = (0, 1, 0)
DOWN = (0, -1, 0)
SIDES = [*DIR.values(), UP, DOWN]
STAIRS = {"tile", "stair", "woodstair"}
SLABS = {"cap", "crest", "half", "desk"}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def read(path):
    def unique(entries):
        result = {}
        for key, value in entries:
            require(key not in result, f"duplicate key: {key}")
            result[key] = value
        return result

    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def library():
    parts = {}
    for file in sorted((ASSETS / "parts").glob("*.json")):
        part = read(file)
        require(part["id"] == file.stem and part["title"] and part["use"], file.name)
        parts[file.stem] = part
    return parts


def xyz(v):
    require(len(v) == 3 and all(type(i) is int for i in v), f"expected integer xyz: {v}")
    return tuple(v)


def add(a, b):
    return tuple(i + j for i, j in zip(a, b))


def neg(p):
    return tuple(-i for i in p)


def region(box):
    a, b = xyz(box[:3]), xyz(box[3:])
    require(all(i <= j for i, j in zip(a, b)), f"invalid bounds: {box}")
    return a, b


def within(p, limits):
    return all(a <= c <= b for a, b, c in zip(*limits, p))


def cells(box):
    a, b = region(box)
    return product(*(range(i, j + 1) for i, j in zip(a, b)))


def rectangle(rect):
    x, y, z, X, Z = rect
    return cells((x, y, z, X, y, Z))


def transform(p, turn, mirror):
    x, y, z = xyz(p)
    if mirror:
        x = -x
    for _ in range(turn // 90):
        x, z = -z, x
    return x, y, z


def rotate_face(face, turn, mirror):
    d = transform(DIR[face], turn, mirror)
    return next(k for k in DIR if DIR[k] == d)


def orient(token, turn, mirror):
    fields = token.split(":")
    if fields[0] in STAIRS:
        require(len(fields) == 3 and fields[2] in ("top", "bottom"), f"stair: {token}")
        fields[1] = rotate_face(fields[1], turn, mirror)
    elif fields[0] in SLABS:
        require(len(fields) == 2 and fields[1] in ("top", "bottom"), f"slab: {token}")
    else:
        require(len(fields) == 1 or token == "lamp:hang", f"unsupported state: {token}")
    return ":".join(fields)


def shape(token):
    # Local 2x2x2 contact mask. Not a game physics or fluid simulation.
    role, *attr = token.split(":")
    if role in STAIRS | SLABS:
        half = int(attr[-1] == "top")
        d = DIR[attr[0]] if role in STAIRS else (0, 0, 0)
        return {p for p in MICRO if p[1] == half or sum((2 * i - 1) * j for i, j in zip(p, d)) > 0}
    return MICRO


MICRO = set(product((0, 1), repeat=3))


def validate_structure(blocks, feet):
    # Furniture, water and leaves must not be used to connect detached stonework.
    weak = {"water", "lamp", "lamp:hang", "cloth", "leaves", "bloom"}
    masks = {t: shape(t) for t in set(blocks.values())}
    load = {p for p, t in blocks.items() if t not in weak}
    roots = set()
    for q in feet:
        p = add(q, UP)
        require(
            q not in blocks and p in load and any(i[1] == 0 for i in masks[blocks[p]]),
            f"bearing unsupported: {p}",
        )
        roots.add(p)
    links = {}

    def connected(a, b, d):
        key = a, b, d
        if key not in links:
            links[key] = any(add(c, neg(d)) in masks[b] for c in masks[a] if add(c, d) not in MICRO)
        return links[key]

    todo = deque(roots)
    while todo:
        p = todo.popleft()
        for d in SIDES:
            q = add(p, d)
            if q in load and q not in roots and connected(blocks[p], blocks[q], d):
                roots.add(q)
                todo.append(q)
    if load - roots:
        raise ValueError(f"floating component: {min(load - roots)}")
    for p, t in blocks.items():
        if t in ("lamp", "lamp:hang", "cloth"):
            d = UP if t == "lamp:hang" else DOWN
            q = add(p, d)
            require(
                q in load and all(c in masks[blocks[q]] for c in MICRO if c[1] == int(d == DOWN)),
                f"fixture contact: {p}",
            )
        if t == "water":
            for d in SIDES[:4] + [DOWN]:
                q = add(p, d)
                require(
                    blocks.get(q) == "water" or q in load and masks[blocks[q]] == MICRO,
                    f"open basin: {q}",
                )
    leaves = {p for p, b in blocks.items() if b in ("leaves", "bloom")}
    todo = deque(p for p, b in blocks.items() if b == "beam")
    while todo and leaves:
        p = todo.popleft()
        for d in SIDES:
            q = add(p, d)
            if q in leaves:
                leaves.remove(q)
                todo.append(q)
    require(not leaves, f"detached foliage: {min(leaves, default=None)}")


def validate_walk(blocks, walk, ports):
    for p, h in walk.items():
        t = blocks.get(p, "")
        role = t.split(":")[0]
        require(
            t
            and role not in STAIRS | {"lamp", "water", "leaves", "bloom", "cloth"}
            and h == 2 * p[1] + (1 if t.endswith(":bottom") else 2),
            f"floor height: {p}",
        )
        for dy in (1, 2):
            require(add(p, (0, dy, 0)) not in blocks, f"headroom: {p}")
    for name, (p, face, width) in ports.items():
        dx, _, dz = DIR[face]
        require(type(width) is int and width > 0 and width % 2 == 1, f"odd port width: {name}")
        for i in range(-(width // 2), width // 2 + 1):
            q = add(p, (dz * i, 0, -dx * i))
            require(q in walk and walk[q] == walk.get(p), f"port clearance: {name} {q}")
    # Flood each declared landing. Two storeys need not be connected inside a single part.
    groups = []
    pending = set(walk)
    while pending:
        p = min(pending)
        pending.remove(p)
        group = {p}
        todo = deque(group)
        while todo:
            p = todo.popleft()
            for dx, _, dz in SIDES[:4]:
                for dy in (-1, 0, 1):
                    q = add(p, (dx, dy, dz))
                    if q in pending and abs(walk[q] - walk[p]) <= 1:
                        pending.remove(q)
                        group.add(q)
                        todo.append(q)
        names = sorted(k for k, v in ports.items() if v[0] in group)
        require(names or not ports, f"unreachable landing: {min(group)}")
        groups.append(names)
    return groups


def compile_plan(scene, parts=None):
    parts = library() if parts is None else dict(parts)
    require(
        set(scene)
        <= {
            "palette",
            "parts",
            "bounds",
            "keep",
            "ground",
            "routes",
            "links",
            "custom",
            "materials",
        },
        "unknown scene field",
    )
    for part in scene.get("custom", []):
        require(
            re.fullmatch("[a-z][a-z0-9_]*", part["id"]) and part["id"] not in parts,
            "duplicate or invalid custom id",
        )
        require(
            set(part) == {"id", "title", "ref", "use", "ports", "walk", "feet", "boxes"},
            "custom fields",
        )
        parts[part["id"]] = part
    palette = read(ASSETS / "palettes.json")[scene["palette"]]
    for role, name in scene.get("materials", {}).items():
        require(role in palette and re.fullmatch("[a-z0-9_]+", name), "material override")
        for suffix, roles in [("_stairs", STAIRS), ("_slab", SLABS)]:
            require(name.endswith(suffix) == (role in roles), "shape class mismatch")
        require(
            name not in {"air", "water", "lava", "structure_void"}
            and role not in {"water", "cloth", "lamp"},
            "reserved material",
        )
        palette[role] = name
    require(scene["parts"], "empty scene")
    blocks, walk, ports, owners = {}, {}, {}, {}
    air, feet, used, labels = set(), set(), set(), set()
    joins = []
    for item in scene["parts"]:
        require(
            set(item) <= {"key", "part", "at", "join", "turn", "mirror"}, "unknown placement field"
        )
        part = parts[item["part"]]
        require(part["boxes"] and part["feet"], "missing geometry or bearings")
        key = item["key"]
        require(
            re.fullmatch("[a-z][a-z0-9_]*", key) and key not in labels, f"invalid instance: {key}"
        )
        labels.add(key)
        turn, mirror = item.get("turn", 0), item.get("mirror", False)
        require(
            type(turn) is int and turn in (0, 90, 180, 270) and type(mirror) is bool, "transform"
        )

        def local(p, turn=turn, mirror=mirror):
            return transform(p, turn, mirror)

        entry = {
            key + "." + k: (local(v[:3]), rotate_face(v[3], turn, mirror), v[4])
            for k, v in part["ports"].items()
        }
        require(("at" in item) != ("join" in item), f"set one of at/join: {key}")
        if "join" in item:
            src, name = item["join"]
            dst = key + "." + name
            a, face, width = ports[src]
            b, other, w = entry[dst]
            require(
                src not in used and DIR[face] == neg(DIR[other]) and width == w,
                f"port conflict: {src} {dst}",
            )
            at = add(add(a, DIR[face]), neg(b))
            joins.append([src, dst])
            used.update([src, dst])
        else:
            at = xyz(item["at"])

        def project(p, at=at, local=local):
            return add(at, local(p))

        for name, (p, d, w) in entry.items():
            ports[name] = (add(at, p), d, w)
        for token, *box in part["boxes"]:
            t = orient(token, turn, mirror)
            require(t == "air" or t.split(":")[0] in palette, f"unknown role: {t}")
            for p in map(project, cells(box)):
                if t == "air":
                    air.add(p)
                else:
                    require(p not in blocks, f"overlap: {p} {owners.get(p)} {key}")
                    blocks[p] = t
                    owners[p] = key
        for rect in part["feet"]:
            for p in map(project, rectangle(rect)):
                feet.add(add(p, DOWN))
        for *rect, h in part["walk"]:
            require(type(h) is int and h in (1, 2), "grade declaration")
            for p in map(project, rectangle(rect)):
                require(p not in walk, f"overlapping route: {p}")
                walk[p] = 2 * p[1] + h
                air.update([add(p, UP), add(p, (0, 2, 0))])
    for src, dst in scene.get("links", []):
        a, face, width = ports[src]
        b, other, w = ports[dst]
        require(
            src not in used
            and dst not in used
            and DIR[face] == neg(DIR[other])
            and width == w
            and add(a, DIR[face]) == b,
            f"secondary join: {src} {dst}",
        )
        used.update([src, dst])
        joins.append([src, dst])
    if air.intersection(blocks):
        raise ValueError(f"reserved air: {min(air.intersection(blocks))}")
    require(feet and feet.isdisjoint(air), "missing or conflicting foundation")
    envelope = air.union(blocks, feet)
    if "bounds" in scene:
        limits = region(scene["bounds"])
        for p in sorted(envelope):
            require(within(p, limits), f"out of bounds: {p}")
    for box in scene.get("keep", []):
        limits = region(box)
        for p in sorted(envelope):
            require(not within(p, limits), f"protected: {p}")
    if "ground" in scene:
        ground = list(map(region, scene["ground"]))
        for p in sorted(feet):
            require(any(within(p, r) for r in ground), f"missing ground: {p}")
        for p in sorted(air.union(blocks)):
            require(not any(within(p, r) for r in ground), f"terrain intersects: {p}")
    validate_structure(blocks, feet)
    groups = validate_walk(blocks, walk, ports)
    for a, b in joins:
        require(walk[ports[a][0]] == walk[ports[b][0]], f"port height: {a} {b}")
    for a, b in joins + scene.get("routes", []):
        require(any(a in g and b in g for g in groups), f"disconnected: {a} {b}")
    return {
        "format": "voxel-kit/1",
        "mode": "offline",
        "palette": palette,
        "theme": scene["palette"],
        "materials": scene.get("materials", {}),
        "blocks": [[*p, t] for p, t in sorted(blocks.items())],
        "clear": sorted(air),
        "support_below": sorted(feet),
        "foundation": "declared" if "ground" in scene else "unverified",
        "walk": [[*p, h] for p, h in sorted(walk.items())],
        "ports": ports,
        "joins": joins,
        "open_ports": sorted(set(ports) - used),
        "components": groups,
        "bill": dict(sorted(Counter(blocks.values()).items())),
    }


def solo(name, palette="highland", turn=0, mirror=False):
    return {
        "palette": palette,
        "parts": [{"key": "unit", "part": name, "turn": turn, "mirror": mirror, "at": [0, 0, 0]}],
    }


def verify(expected, candidate):
    # Compare against an independently frozen blueprint, including required voids.
    require(
        candidate["format"] == expected["format"] and candidate["palette"] == expected["palette"],
        "format or palette drift",
    )

    def index(rows):
        out = {}
        for *p, t in rows:
            p = xyz(p)
            require(p not in out, f"duplicate coordinate: {p}")
            out[p] = t
        return out

    a, b = index(expected["blocks"]), index(candidate["blocks"])
    require(
        a and all(isinstance(t, str) and t for t in [*a.values(), *b.values()]), "invalid blocks"
    )
    required = set(map(xyz, expected["clear"]))
    void = set(map(xyz, candidate["clear"]))
    misses = []
    for p in sorted(set(a) | set(b) | required | void):
        if p in b and (p in required or p in void):
            misses.append(["blocked", p])
        elif a.get(p) != b.get(p):
            misses.append(
                ["material" if p in a and p in b else "missing" if p in a else "extra", p]
            )
        elif (p in required) != (p in void):
            misses.append(["clearance_mask", p])
    for field in (
        "support_below",
        "walk",
        "ports",
        "open_ports",
        "joins",
        "components",
        "foundation",
        "mode",
        "theme",
        "bill",
        "materials",
    ):
        if json.dumps(expected[field], sort_keys=True) != json.dumps(
            candidate[field], sort_keys=True
        ):
            misses.append([field, None])
    return misses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmd = parser.add_subparsers(dest="cmd", required=True)
    cmd.add_parser("list")
    one = cmd.add_parser("part")
    one.add_argument("id")
    one.add_argument("--palette", default="highland")
    one.add_argument("--turn", type=int, default=0)
    one.add_argument("--mirror", action="store_true")
    build = cmd.add_parser("build")
    build.add_argument("scene", type=Path)
    for sub in (one, build):
        sub.add_argument("--out", type=Path, required=True)
    diff = cmd.add_parser("check")
    diff.add_argument("reference", type=Path)
    diff.add_argument("candidate", type=Path)
    args = parser.parse_args()
    if args.cmd == "list":
        for key, p in library().items():
            print(key, p["title"], " | ", p["use"])
        return 0
    if args.cmd == "check":
        errors = verify(read(args.reference), read(args.candidate))
        print(json.dumps({"differences": len(errors), "first": errors[:8]}))
        return int(bool(errors))
    scene = (
        read(args.scene)
        if args.cmd == "build"
        else solo(args.id, args.palette, args.turn, args.mirror)
    )
    design = compile_plan(scene)
    with args.out.open("x", encoding="utf-8") as file:
        json.dump(design, file, ensure_ascii=False, sort_keys=True)
    print(
        json.dumps(
            {
                "blocks": len(design["blocks"]),
                "clear": len(design["clear"]),
                "foundation": design["foundation"],
                "open_ports": design["open_ports"],
            }
        )
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, IndexError, OSError, AttributeError) as e:
        print(f"invalid: {e}", file=sys.stderr)
        sys.exit(2)
