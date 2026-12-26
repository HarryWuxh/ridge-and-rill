"""Lay out equal bays or check a specified mirror plane. Offline only."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rotation import DIR


def bays(length, count, pier=1, minimum=1):
    """Inclusive local indices. Each internal pier belongs to both bays."""
    if min(length, count, pier, minimum) < 1 or count > 1024:
        raise ValueError("positive dimensions required; at most 1024 bays")
    space = length - pier * (count + 1)
    gap = space // count
    if (space - count * gap) % 2:
        # With odd count, a one-unit reduction frees an even total for the ends.
        gap -= 1
    edge, odd = divmod(space - count * gap, 2)
    if odd or gap < minimum:
        raise ValueError("no equal bays with mirrored ends; adjust span, pier or count")
    starts = [edge + i * (gap + pier) for i in range(count + 1)]
    return {
        "length": length,
        "center": (length - 1) / 2,
        "end_margin_each": edge,
        "clear_width": gap,
        "piers": [[s, s + pier - 1] for s in starts],
        "openings": [[s + pier, t - 1] for s, t in zip(starts, starts[1:])],
    }


def signature(spec, mirror=None):
    # Deliberately narrow. Never treat an unknown directional state as symmetric.
    name, _, tail = spec.partition(" ")
    pairs = list(DIR.finditer(tail))
    if tail and (not pairs or tail != "[" + ",".join(m[0] for m in pairs) + "]"):
        raise ValueError("invalid block state: " + spec)
    result = {}
    for m in pairs:
        k, v = m.groups()
        if k in result:
            raise ValueError("duplicate state: " + spec)
        if k == "weirdo_direction" and name.endswith("_stairs") and v in ("0", "1", "2", "3"):
            if mirror == ("x" if int(v) < 2 else "z"):
                v = str(int(v) ^ 1)
        elif k not in ("pillar_axis", "minecraft:vertical_half", "upside_down_bit",
                       "hanging", "persistent_bit", "update_bit"):
            raise ValueError("unsupported mirror state: " + spec)
        result[k] = v
    return name, tuple(sorted(result.items()))


def check(data, axis, box=None):
    import numpy as np
    from preflight import region

    if axis not in ("x", "z"):
        raise ValueError("choose x or z to reverse")
    if box is None:
        start = data["origin"].tolist()
        box = start + [i + int(d) - 1 for i, d in zip(start, data["blocks"].shape)]
    if len(box) != 6:
        raise ValueError("expected XYZ and XYZ inclusive")
    r = region(data, box)
    if "surveyed" in r and not r["surveyed"].all():
        raise ValueError("unmeasured cell in mirror box")
    dim = 0 if axis == "x" else 2
    ids, lookup = np.unique(r["blocks"], return_inverse=True)
    names = [str(data["palette"][i]) for i in ids]
    sigs = {signature(name): i for i, name in enumerate(names)}
    if len(sigs) != len(names):
        raise ValueError("duplicate normalized states")
    reflected = np.array([sigs.get(signature(name, axis), -1) for name in names])
    grid = lookup.reshape(r["blocks"].shape)
    lights = r["light_levels"]
    if grid.shape[dim] < 2:
        raise ValueError("need at least two cells across the selected dimension")
    # Keep the middle cell too: a stair on the centerline can face off-axis.
    take = [slice(None)] * 3
    take[dim] = slice((grid.shape[dim] + 1) // 2)
    part = tuple(take)
    bad_material = reflected[grid[part]] != np.flip(grid, dim)[part]
    bad_light = lights[part] != np.flip(lights, dim)[part]
    bad = bad_material | bad_light
    result = dict(axis=axis, center=(box[dim] + box[dim + 3]) / 2,
                  pairs_including_center=bad.size, mismatches=int(bad.sum()),
                  block_pairs=int(bad_material.sum()), hidden_light_pairs=int(bad_light.sum()))
    if result["mismatches"]:
        def describe(pt):
            return {"xyz": [int(i) + j for i, j in zip(pt, box)],
                    "state": names[grid[tuple(pt)]] or "air",
                    "hidden_light": int(lights[tuple(pt)])}
        p = list(np.unravel_index(bad.argmax(), bad.shape))
        q = p.copy()
        q[dim] = grid.shape[dim] - 1 - p[dim]
        result["first"] = [describe(p), describe(q)]
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    b = sub.add_parser("bays")
    b.add_argument("--length", type=int, required=True)
    b.add_argument("--count", type=int, required=True)
    b.add_argument("--pier", type=int, default=1)
    b.add_argument("--min-gap", type=int, default=1)
    c = sub.add_parser("check")
    one = c.add_mutually_exclusive_group(required=True)
    one.add_argument("--id")
    one.add_argument("--plan", type=Path)
    one.add_argument("--observed", type=Path)
    c.add_argument("--axis", choices=("x", "z"), required=True, help="dimension to reverse")
    c.add_argument("--box", nargs=6, type=int, help="inclusive XYZ XYZ")
    args = cli.parse_args()
    if args.command == "bays":
        report = bays(args.length, args.count, args.pier, args.min_gap)
    elif args.id:
        from details import catalog, load_detail
        import numpy as np

        row = catalog().get(args.id)
        if not row:
            raise ValueError("unknown asset")
        data = load_detail(row)
        data["origin"] = np.zeros(3, dtype=int)
        report = check(data, args.axis, args.box)
        report.update(asset=args.id, sha256=row["sha256"])
    else:
        from preflight import load

        if not args.box:
            raise ValueError("supply the intended --box in world coordinates")
        data, digest = load(args.plan or args.observed, observation=args.observed is not None)
        report = check(data, args.axis, args.box)
        report.update(box=args.box, sha256=digest)
    print(json.dumps(report, ensure_ascii=False))
    return int(bool(report.get("mismatches")))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ImportError, ValueError, OSError, KeyError) as exc:
        print("not checked:", exc, file=sys.stderr)
        sys.exit(2)
