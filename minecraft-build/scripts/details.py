"""Inspect and place archived local designs offline. No world I/O."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np

if __package__:
    from .preflight import require
    from .rotation import CARD, DIR, quarter
else:
    from preflight import require
    from rotation import CARD, DIR, quarter

ROOT = Path(__file__).resolve().parents[1] / "assets" / "details"
ARRAYS = {"blocks", "palette", "clear", "bearing", "light_levels"}
FACES = ((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def catalog():
    rows = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    out = {r["id"]: r for r in rows}
    require(
        len(out) == len(rows) > 0 and all(re.fullmatch("[a-z][a-z-]*", s) for s in out),
        "invalid or duplicate asset ID",
    )
    return out


def load_detail(row):
    path = ROOT / (row["id"] + ".npz")
    require(digest(path) == row["sha256"], row["id"] + ": model digest mismatch")
    with np.load(path, allow_pickle=False) as data:
        require(set(data.files) == ARRAYS and len(data.files) == len(ARRAYS), "unexpected metadata")
        a = {k: data[k] for k in ARRAYS}
    validate(row, a)
    return a


def validate(r, a):
    b = a["blocks"]
    pp = a["palette"]
    l = a["light_levels"]
    c = a["clear"]
    s = a["bearing"]
    require(
        b.shape == tuple(r["size"]) and all(a[k].shape == b.shape for k in ARRAYS - {"palette"}),
        "shape",
    )
    require(
        pp.ndim == 1
        and pp.dtype.kind == "U"
        and pp[0] == ""
        and len(set(pp)) == len(pp) == r["states"] + 1,
        "palette",
    )
    require(
        b.dtype.kind in "ui"
        and b.max() < len(pp)
        and b.min() >= 0
        and len(np.unique(b[b > 0])) == len(pp) - 1,
        "palette index",
    )
    require(
        c.dtype == s.dtype == np.bool_ and l.dtype.kind in "ui" and l.max() <= 15 and l.min() >= 0,
        "types",
    )
    require(
        not (c & (b != 0)).any() and not (s & (b == 0)).any() and not ((l > 0) & ~c).any(),
        "overlap",
    )
    for key, arr in [("blocks", b), ("clear", c), ("lights", l), ("bearing", s)]:
        require(np.count_nonzero(arr) == r[key], key + " count mismatch")
    anchor = np.asarray(r["anchor"])
    require(
        anchor.shape == (3,)
        and anchor.dtype.kind in "iu"
        and ((anchor >= 0) & (anchor < b.shape)).all(),
        "anchor",
    )

    for port in r["ports"]:
        p = np.asarray(port["point"])
        require(
            p.shape == (3,) and p.dtype.kind in "iu" and ((p >= 0) & (p < b.shape)).all(),
            "port bounds",
        )
        i, j, k = p
        require(
            port["outward"] in CARD
            and b[i, j, k]
            and pp[b[i, j, k]] == port["state"]
            and not b[i, j + 1 : j + 3, k].any(),
            "port changed or obstructed: " + port["name"],
        )


def turn(a, anchor):
    pivot = [a["blocks"].shape[2] - 1 - anchor[2], anchor[1], anchor[0]]
    return {
        k: np.array([quarter(s) for s in v]) if k == "palette" else np.rot90(v, 1, (0, 2))
        for k, v in a.items()
    }, pivot


def ports_at(row, origin, degrees):
    out = []
    for p in row["ports"]:
        x, y, z = p["point"]
        width, _, depth = row["size"]
        state = p["state"]
        side = CARD.index(p["outward"])
        for _ in range(degrees // 90):
            x, z = depth - 1 - z, x
            width, depth = depth, width
            state = quarter(state)
            side = (side + 1) % 4
        out.append(
            {
                "name": p["name"],
                "point": (np.array([x, y, z]) + origin).tolist(),
                "outward": CARD[side],
                "state": state,
            }
        )
    return out


def place(row, at, degrees=0):
    require(degrees in (0, 90, 180, 270), "quarter turns only")
    a = load_detail(row)
    pivot = row["anchor"]
    for _ in range(degrees // 90):
        a, pivot = turn(a, pivot)
    origin = np.asarray(at, dtype=np.int64) - pivot
    return dict(
        **a,
        ports_json=np.array(json.dumps(ports_at(row, origin, degrees))),
        origin=origin,
        anchor=np.array(pivot),
        rotation=np.array(degrees),
        asset=np.array(row["id"]),
        source_sha256=np.array(row["sha256"]),
    )


def attachments(a):
    # Plausible neighbouring blocks, not a simulator of the game's placement rules.
    g = a["blocks"]
    pp = a["palette"].tolist()
    padded = np.pad(g, 1)
    for n, m in enumerate(pp):
        block = m.split(" ")[0]
        fields = dict(DIR.findall(m))
        bed = block == "bed"
        door = block.endswith("_door")
        if block == "lantern":
            delta = (0, 1 if fields.get("hanging") == "true" else -1, 0)
        elif block.endswith("trapdoor") and fields.get("open_bit") == "true":
            delta = FACES[int(fields["direction"]) ^ 1]
        elif block.endswith("_button") and "facing_direction" in fields:
            delta = ((0, 1, 0), (0, -1, 0), *FACES[2:], *FACES[:2])[int(fields["facing_direction"])]
        elif bed:
            v = FACES[(2, 1, 3, 0)[int(fields["direction"])]]
            delta = tuple(-i for i in v) if fields["head_piece_bit"] == "true" else v
        elif door:
            delta = (0, -1 if fields["upper_block_bit"] == "true" else 1, 0)
        else:
            continue
        for p in np.argwhere(g == n):
            other = pp[padded[tuple(p + 1 + delta)]]
            ok = bool(other)
            if bed or door:
                key = "head_piece_bit" if bed else "upper_block_bit"
                want = dict(fields)
                want[key] = "false" if fields[key] == "true" else "true"
                ok = other.split(" ")[0] == block and dict(DIR.findall(other)) == want
            elif block.endswith(("trapdoor", "_button")):
                ok = ok and not any(w in other for w in ("trapdoor", "_button"))
            require(ok, f"{block} attachment at {p.tolist()}")


def connected(b):
    pts = set(map(tuple, np.argwhere(b != 0).tolist()))
    todo = [pts.pop()]
    for x, y, z in todo:
        for p in (
            (x + 1, y, z),
            (x - 1, y, z),
            (x, y + 1, z),
            (x, y - 1, z),
            (x, y, z + 1),
            (x, y, z - 1),
        ):
            if p in pts:
                pts.remove(p)
                todo.append(p)
    require(not pts, "disconnected block group")


def verify(graphics=False):
    rows = catalog()
    require(set(rows) == {p.stem for p in ROOT.glob("*.npz")}, "catalog coverage")
    images = 0
    if graphics:
        from PIL import Image

        if __package__:
            from .detail_gallery import gallery as regenerate
        else:
            from detail_gallery import gallery as regenerate
        folder = ROOT / "views"
        manifest = json.loads((folder / "images.json").read_text())
        require(set(rows) == set(manifest), "plate coverage")
        gallery = (ROOT / "index.html").read_text(encoding="utf-8")
        require(gallery == regenerate(folder), "HTML does not match model catalog")
    for key, r in rows.items():
        try:
            a = load_detail(r)
            connected(a["blocks"])
            b = a
            pt = r["anchor"]
            for angle in range(0, 360, 90):
                for p in ports_at(r, np.zeros(3, dtype=int), angle):
                    require(
                        b["palette"][b["blocks"][tuple(p["point"])]] == p["state"],
                        "rotated port mismatch",
                    )
                attachments(b)
                b, pt = turn(b, pt)
            require(
                pt == r["anchor"] and all(np.array_equal(a[k], b[k]) for k in a),
                "rotation round-trip",
            )
            if graphics:
                entry = manifest[key]
                require(
                    entry["model"] == r["sha256"] and entry["images"][0]["view"] == r["view"],
                    "stale plate",
                )
                for img in entry["images"]:
                    f = folder / img["file"]
                    require(
                        digest(f) == img["sha256"] and "views/" + f.name in gallery,
                        "image mismatch",
                    )
                    with Image.open(f) as im:
                        require(
                            min(im.size) >= 900
                            and max(hi - lo for lo, hi in im.convert("RGB").getextrema()) > 60,
                            "empty or thumbnail",
                        )
                    images += 1
        except (ValueError, KeyError, IndexError) as e:
            raise ValueError(f"{key}: {e}") from e
    return {
        "models": len(rows),
        "ports": sum(len(r["ports"]) for r in rows.values()),
        "instances_including_overlaps": sum(r["blocks"] for r in rows.values()),
        "orientations": 4 * len(rows),
        "plates": images if graphics else "not checked",
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("verify").add_argument("--graphics", action="store_true")
    sub.add_parser("inspect").add_argument("id")
    out = sub.add_parser("place")
    out.add_argument("id")
    out.add_argument("--at", nargs=3, metavar=("X", "Y", "Z"), type=int, required=True)
    out.add_argument("--turn", choices=(0, 90, 180, 270), type=int, default=0)
    out.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    rows = catalog()
    if args.command == "list":
        for k, r in rows.items():
            print(
                k,
                r["kind"],
                r["title"],
                "x".join(map(str, r["size"])),
                r["blocks"],
                r["ref"],
                sep="\t",
            )
    elif args.command == "verify":
        print(json.dumps(verify(args.graphics)))
    elif args.command == "inspect":
        r = rows[args.id]
        a = load_detail(r)
        counts = np.bincount(a["blocks"].flatten())
        print(
            json.dumps(
                dict(**r, bill=dict(zip(a["palette"][1:].tolist(), counts[1:].tolist()))),
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        r = rows[args.id]
        placed = place(r, args.at, args.turn)
        with args.out.open("xb") as f:
            np.savez_compressed(f, **placed)
        with np.load(args.out, allow_pickle=False) as read:
            require(all(np.array_equal(placed[k], read[k]) for k in placed), "export drift")
        print(
            json.dumps(
                {
                    "asset": args.id,
                    "origin": placed["origin"].tolist(),
                    "shape": placed["blocks"].shape,
                    "anchor": args.at,
                    "rotation": args.turn,
                    "world": "not accessed",
                }
            )
        )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError) as e:
        sys.exit(f"error: {e}")
