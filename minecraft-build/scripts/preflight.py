"""Read-only normalized NPZ integrity and three-way comparison. Never issues edits."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile

import numpy as np


SHARED = {"origin", "surveyed", "palette", "blocks", "light_levels"}
PLAN = {"base", "base_lights", "changed", "light_changed"}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def load(path, observation=False, pin=None):
    raw = Path(path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(pin is None or digest == pin.lower(), "model SHA-256 mismatch")
    with np.load(io.BytesIO(raw), allow_pickle=False) as archive:
        fields = SHARED if observation else SHARED | PLAN
        require(len(set(archive.files)) == len(archive.files), "duplicate arrays")
        require(fields <= set(archive.files), "missing: " + str(sorted(fields - set(archive.files))))
        if observation:
            require(PLAN.isdisjoint(archive.files), "expected independent observation, not a plan")
        a = {k: archive[k] for k in fields}
    origin, palette, surveyed = a["origin"], a["palette"], a["surveyed"]
    require(origin.shape == (3,) and origin.dtype.kind in "iu", "invalid XYZ origin")
    require(palette.ndim == 1 and palette.size > 0 and palette.dtype.kind == "U", "invalid palette")
    require(palette[0] == "" and len(set(palette)) == len(palette), "invalid air or duplicate palette")
    require(not any(not s.strip() or s in ("air", "minecraft:air") for s in palette[1:]),
            "ambiguous air representation")
    require(surveyed.ndim == 3 and surveyed.size and surveyed.dtype.kind == "b", "invalid surveyed")
    for k in fields - {"origin", "palette", "surveyed"}:
        x = a[k]
        require(x.shape == surveyed.shape, "shape: " + k)
        if k in ("changed", "light_changed"):
            require(x.dtype.kind == "b", "mask type: " + k)
        else:
            require(x.dtype.kind in "ui" and x.min() >= 0, "integer data: " + k)
            limit = len(palette) if k in ("base", "blocks") else 16
            require(x.max() < limit, "out of range: " + k)
    require(not np.any((a["blocks"] != 0) & (a["light_levels"] != 0)), "occupied light cell")
    if not observation:
        require(not np.any((a["base"] != 0) & (a["base_lights"] != 0)), "occupied base light")
        require(np.array_equal(a["changed"], a["blocks"] != a["base"]), "stale changed")
        require(np.array_equal(a["light_changed"], a["light_levels"] != a["base_lights"]),
                "stale light_changed")
        require(not np.any((a["changed"] | a["light_changed"]) & ~surveyed), "unsurveyed delta")
        require(np.any(surveyed), "empty survey")
    return a, digest


def region(a, box):
    slices = []
    for lo, hi, start, size in zip(box[:3], box[3:], a["origin"].tolist(), a["blocks"].shape):
        require(start <= lo <= hi < start + size, "box reversed or outside input grid")
        slices.append(slice(lo - start, hi - start + 1))
    return {k: v[tuple(slices)] for k, v in a.items() if v.ndim == 3}


def compare(plan, observed, box):
    p, o = region(plan, box), region(observed, box)
    # Palette indices are local. Unknown tokens cannot match even a shared numeric ID.
    ids = {token: i for i, token in enumerate(plan["palette"])}
    lookup = np.array([ids.get(token, -1) for token in observed["palette"]], dtype=np.int64)
    actual = lookup[o["blocks"]]
    known = p["surveyed"] & o["surveyed"]
    change = p["changed"] | p["light_changed"]
    before = (actual == p["base"]) & (o["light_levels"] == p["base_lights"])
    after = (actual == p["blocks"]) & (o["light_levels"] == p["light_levels"])
    masks = {
        "unknown": ~known,
        "already": known & change & after,
        "pending": known & change & before,
        "conflict": known & change & ~before & ~after,
        "context_drift": known & ~change & ~before,
        "unchanged": known & ~change & before,
    }
    counts = {k: int(m.sum()) for k, m in masks.items()}
    require(sum(counts.values()) == known.size, "classification not exhaustive")
    examples = {}
    for key in ("unknown", "conflict", "context_drift", "pending"):
        if counts[key]:
            # One reproducible point per case without building a huge list of XYZs.
            pos = np.unravel_index(masks[key].argmax(), known.shape)
            examples[key] = [int(i) + j for i, j in zip(pos, box[:3])]
    return {
        "box_inclusive": box,
        "counts": counts,
        "first_xyz": examples,
        "outside_box_delta": int((plan["changed"] | plan["light_changed"]).sum() - change.sum()),
        "unknown_delta": int((~known & change).sum()),
    }


def run(args):
    p, digest = load(args.model, pin=args.expect_sha256)
    report = {
        "mode": "integrity",
        "model_sha256": digest,
        "origin": p["origin"].tolist(),
        "shape_xyz": p["blocks"].shape,
        "surveyed": int(p["surveyed"].sum()),
        "unobserved": int((~p["surveyed"]).sum()),
        "delta_union": int((p["changed"] | p["light_changed"]).sum()),
    }
    if args.observed:
        o, report["observed_sha256"] = load(args.observed, observation=True)
        report["mode"] = "readback" if args.readback else "compare"
        report.update(compare(p, o, args.box))
        counts = report["counts"]
        blocked = ["unknown", "conflict", "context_drift"]
        if args.readback:
            blocked.append("pending")
        report["blockers"] = [k for k in blocked if counts[k]]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--expect-sha256")
    parser.add_argument("--observed", type=Path, help="independent, normalized snapshot NPZ")
    parser.add_argument("--box", nargs=6, type=int, metavar=("X0", "Y0", "Z0", "X1", "Y1", "Z1"))
    parser.add_argument("--readback", action="store_true", help="also fail on pending cells")
    args = parser.parse_args()
    if bool(args.observed) != bool(args.box) or (args.readback and not args.observed):
        parser.error("--observed and --box are required together; --readback requires both")
    try:
        report = run(args)
    except (OSError, ValueError, TypeError, EOFError, KeyError, zipfile.BadZipFile) as exc:
        print(json.dumps({"invalid": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report.get("blockers") else 0


if __name__ == "__main__":
    sys.exit(main())
