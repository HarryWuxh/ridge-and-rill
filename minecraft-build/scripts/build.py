"""Portable Bedrock construction plans. No connection or game writes; Python 3.9+ only."""

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
import uuid
import zipfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from rotation import DIR, quarter

ROOT = HERE.parent
PACK = ROOT / "assets" / "Builder.mcpack"
SOURCE = ROOT / "assets" / "details"
HEADER = "export const library = "
# Negative values never become writes. An unlisted coordinate is not owned.
CLEAR, FLOOR, CEILING, WATER = -1, -2, -3, -4


def check(ok, why):
    if not ok:
        raise ValueError(why)


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def block(spec):
    name, _, tail = spec.partition(" ")
    check(re.fullmatch(r"[a-z][a-z0-9_]{0,62}", name), "invalid block name")
    check(
        name
        not in (
            "air",
            "structure_void",
            "water",
            "flowing_water",
            "lava",
            "flowing_lava",
            "fire",
            "tnt",
            "portal",
            "end_portal",
            "barrier",
            "structure_block",
            "jigsaw",
        )
        and not name.endswith("command_block"),
        "not a construction material",
    )
    states = {}
    if tail:
        matches = list(DIR.finditer(tail))
        check(
            matches and "[" + ",".join(m[0] for m in matches) + "]" == tail, "invalid state syntax"
        )
        for m in matches:
            key, raw = m.groups()
            val = json.loads(raw)
            check(
                key not in states and re.fullmatch(r"(?:minecraft:)?[a-z_0-9]+", key),
                "invalid state key",
            )
            check(
                not isinstance(val, str) or re.fullmatch(r"[a-z_0-9]+", val), "invalid state value"
            )
            states[key] = val
    # Archive names are preserved; emit current Bedrock identifiers.
    name = {"chain": "iron_chain", "bricks": "brick_block"}.get(name, name)
    late = name.endswith(
        ("carpet", "door", "button", "candle", "sign", "leaves", "vine", "tulip", "light", "flower")
    ) or name in {"bed", "poppy", "oxeye_daisy", "azalea_leaves_flowered", "lantern"}
    phase = (
        1
        if name == "iron_chain"
        else 3
        if name.startswith("light_block_") or name == "lantern"
        else 2
        if late
        else 0
    )
    return [name, states, phase]


def palette_row(spec):
    variants = []
    for _ in range(4):
        variants.append(block(spec))
        spec = quarter(spec)
    return variants


def compile_model(title, points, source):
    pal, lookup, cells = [], {}, {}
    for x, y, z, spec in points:
        key = (x, y, z)
        check(
            all(type(c) is int and abs(c) <= 192 for c in key) and key not in cells,
            f"invalid/duplicate point: {key}",
        )
        if type(spec) is int:
            check(spec in (CLEAR, FLOOR, CEILING, WATER), "bad mask")
            idx = spec
        else:
            check(isinstance(spec, str), "expected a named state")
            if spec not in lookup:
                lookup[spec] = len(pal)
                pal.append(palette_row(spec))
            idx = lookup[spec]
        cells[key] = idx
    check(
        pal and len(cells) <= 250000 and any(i in (FLOOR, CEILING) for i in cells.values()),
        "need blocks and a ground or ceiling contact",
    )
    for (x, y, z), i in cells.items():
        if i in (FLOOR, CEILING):
            check(cells.get((x, y + (1 if i == FLOOR else -1), z), -1) >= 0, "orphan contact")
    # Runs increase along local Z. Never span a missing cell.
    runs = []
    for (x, y, z), i in sorted(cells.items()):
        if runs and runs[-1][:2] == [x, y] and runs[-1][2] + runs[-1][3] == z and runs[-1][4] == i:
            runs[-1][3] += 1
        else:
            runs.append([x, y, z, 1, i])
    return dict(title=title, source=source, palette=pal, runs=runs)


def archive():
    # Release-maintainer path only. Recipients use the compiled data inside the pack.
    import details

    for name, row in details.catalog().items():
        a = details.load_detail(row)
        ax, ay, az = row["anchor"]

        def points():
            for x, y, z in itertools.product(*(range(s) for s in row["size"])):
                v = a["blocks"][x, y, z]
                level = a["light_levels"][x, y, z]
                if v:
                    s = str(a["palette"][v])
                    if s.partition(" ")[0] in ("water", "flowing_water"):
                        s = WATER
                elif level:
                    s = f"light_block_{int(level)}"
                elif a["clear"][x, y, z]:
                    s = CLEAR
                else:
                    continue
                yield x - ax, y - ay, z - az, s
                if y == 0 and a["bearing"][x, y, z]:
                    yield x - ax, -ay - 1, z - az, FLOOR
            if name == "chandelier":
                top = row["size"][1] - 1
                for x, z in zip(*a["blocks"][:, top, :].nonzero()):
                    yield int(x) - ax, top + 1 - ay, int(z) - az, CEILING

        model = compile_model(row["title"], points(), row["sha256"])
        model["ports"] = row["ports"]
        model["anchor"] = row["anchor"]
        yield name, model


def library(path=PACK):
    with zipfile.ZipFile(path) as z:
        src = z.read("scripts/library.js").decode("utf-8")
    check(src.startswith(HEADER) and src.endswith(";\n"), "invalid library")
    return {k: json.loads(v) for k, v in json.loads(src[len(HEADER) : -2]).items()}


def write_pack(models, path):
    payload = (HEADER + encode({k: encode(v) for k, v in models.items()}) + ";\n").encode()
    runtime = (HERE / "bedrock.js").read_bytes()
    uid = hashlib.sha256(payload + runtime).hexdigest()

    def ident(k):
        return str(uuid.uuid5(uuid.NAMESPACE_URL, "minecraft-build:" + uid + ":" + k))

    version = [1, 0, 0]
    manifest = {
        "format_version": 2,
        "header": {
            "name": "Builder | " + str(len(models)) + " | " + uid[:8],
            "description": "Manual only: /scriptevent mb:list 1",
            "uuid": ident("header"),
            "version": version,
            "min_engine_version": [1, 21, 130],
        },
        "modules": [
            {"type": "data", "uuid": ident("data"), "version": version},
            {
                "type": "script",
                "language": "javascript",
                "uuid": ident("script"),
                "version": version,
                "entry": "scripts/main.js",
            },
        ],
        "dependencies": [{"module_name": "@minecraft/server", "version": "2.3.0"}],
    }
    with zipfile.ZipFile(path, "x") as z:
        for name, data in [
            ("manifest.json", encode(manifest).encode()),
            ("LICENSE.txt", (ROOT / "LICENSE").read_bytes()),
            ("NOTICE.txt", (ROOT / "NOTICE.md").read_bytes()),
            ("scripts/library.js", payload),
            ("scripts/main.js", runtime),
        ]:
            z.writestr(zipfile.ZipInfo(name), data, compress_type=zipfile.ZIP_DEFLATED)


def rotate(x, z, turn):
    return ((x, z), (-z, x), (-x, -z), (z, -x))[turn]


def plan(name, m, at, angle):
    check(angle in (0, 90, 180, 270), "invalid rotation")
    t = angle // 90
    pal = [row[t] for row in m["palette"]]
    cells = []
    for x, y, z, n, i in m["runs"]:
        for j in range(n):
            dx, dz = rotate(x, z + j, t)
            X, Y, Z = at[0] + dx, at[1] + y, at[2] + dz
            check(-64 <= Y <= 319 and max(abs(X), abs(Z)) < 29999984, "out of overworld bounds")
            cells.append([X, Y, Z, i])

    def key(c):
        phase = pal[c[3]][2] if c[3] >= 0 else -1
        return phase, -c[1] if phase == 1 else c[1], c[0], c[2]

    cells.sort(key=key)
    return dict(
        format=1, asset=name, at=at, turn=angle, source=m["source"], palette=pal, cells=cells
    )


def summary(p):
    cells = p["cells"]
    lo, hi = ([fn(c[k] for c in cells) for k in range(3)] for fn in (min, max))
    return dict(
        asset=p["asset"],
        bounds=[lo, hi],
        writes=sum(c[3] >= 0 for c in cells),
        checks=len(cells),
        water_deferred=sum(c[3] == WATER for c in cells),
        sha256=hashlib.sha256(encode(p).encode()).hexdigest(),
    )


def custom(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    check(
        re.fullmatch(r"[a-z][a-z-]{0,50}", obj["id"]) and set(obj) == {"id", "cells"},
        "expected id and cells",
    )
    return {obj["id"]: compile_model(obj["id"], obj["cells"], hashlib.sha256(raw).hexdigest())}


def references(ids):
    """Read only the selected design notes and view paths, without loading block data."""
    rows = {r["id"]: r for r in json.loads((SOURCE / "catalog.json").read_text(encoding="utf-8"))}
    views = json.loads((SOURCE / "views/images.json").read_text(encoding="utf-8"))
    result = []
    for name in dict.fromkeys(ids):
        check(name in rows, "unknown reference: " + name)
        row = rows[name]
        plate = views[name]
        check(plate["model"] == row["sha256"], "stale preview: " + name)
        item = {key: row[key] for key in ("id", "title", "kind", "note", "size", "anchor", "ports")}
        item["views"] = {
            image["role"]: "assets/details/views/" + image["file"] for image in plate["images"]
        }
        guide = ROOT / "assets" / (name + ".html")
        if guide.is_file():
            item["layers"] = guide.relative_to(ROOT).as_posix()
        result.append(item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("reference", help="offline notes and views for selected designs").add_argument("ids", nargs="+")
    sub.add_parser("list")
    sub.add_parser("check")
    pack = sub.add_parser("pack")
    pack.add_argument("--out", type=Path, required=True)
    pack.add_argument("--model", type=Path)
    pack.add_argument("--recompile", action="store_true", help="maintainer: use NumPy archive")
    pl = sub.add_parser("plan")
    pl.add_argument("id")
    pl.add_argument("--model", type=Path)
    pl.add_argument("--at", type=int, nargs=3, required=True)
    pl.add_argument("--turn", type=int, default=0)
    pl.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.action == "reference":
        print(encode(references(args.ids)))
        return
    if args.action == "pack" and args.recompile:
        check(not args.model, "choose one source")
        lib = dict(archive())
    else:
        lib = custom(args.model) if getattr(args, "model", None) else library()
    if args.action == "list":
        for name, m in lib.items():
            print(name, m["title"], sum(r[3] for r in m["runs"] if r[4] >= 0))
    elif args.action == "plan":
        p = plan(args.id, lib[args.id], args.at, args.turn)
        with args.out.open("xb") as f:
            f.write(encode(p).encode())
        print(encode(summary(p)))
    elif args.action == "pack":
        write_pack(lib, args.out)
        print(args.out, len(lib))
    else:
        rows = json.loads((SOURCE / "catalog.json").read_text(encoding="utf-8"))
        check(len(rows) == len(lib) > 0, "missing models")
        with zipfile.ZipFile(PACK) as z:
            check(
                z.testzip() is None
                and z.read("scripts/main.js") == (HERE / "bedrock.js").read_bytes(),
                "stale pack",
            )
        for r in rows:
            name = r["id"]
            m = lib[name]
            check(
                m["source"]
                == r["sha256"]
                == hashlib.sha256((SOURCE / (name + ".npz")).read_bytes()).hexdigest(),
                name + " archive changed",
            )
            p = plan(name, m, [0, 100, 0], 0)
            s = summary(p)
            check(
                s["writes"] + s["water_deferred"] == r["blocks"] + r["lights"]
                and sum(c[3] in (CLEAR, WATER) for c in p["cells"])
                == r["clear"] - r["lights"] + s["water_deferred"],
                name + " count",
            )
        print(f"OK: {len(lib)} assets; runtime, source digests and cell counts; no game contacted")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError, ImportError, zipfile.BadZipFile) as exc:
        sys.exit(f"failed: {exc}")
