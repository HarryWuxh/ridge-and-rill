"""Read-only acceptance rules for designed edges, usable storage and planted slopes."""
import argparse
import json
from pathlib import Path
import re
import sys
import zipfile

from preflight import load, require
from surface_audit import analyze, full_cube, shift

# Bedrock barrel facing_direction, not the stair or trapdoor direction.
FRONT = {5: 0, 4: 1, 3: 2, 2: 3}


def clearance_failures(floors, expected, observed):
    """Canonical block names from two independent readers, not two normalized grids.

    Keep invisible light blocks distinct from air. No implicit clearance permission:
    report even replaceable plants. Callers must bound the floor set explicitly.
    """
    errors = []
    seen = set()
    for x, y, z in floors:
        for dy in (1, 2):
            p = x, y + dy, z
            if p in seen:
                continue
            seen.add(p)
            goal, now = expected(p), observed(p)
            require(goal not in ("?", None, "") and now not in ("?", None, ""),
                    f"unmeasured clearance: {p}")
            if goal == "air" and now != "air":
                errors.append({"xyz": p, "actual": now})
    require(seen, "empty clearance sample")
    return errors


def check(a, digest, walk, policy):
    surface = analyze(a, digest, walk)
    nodes = set(map(tuple, walk["floor_xyz"]))
    origin = a["origin"].tolist()
    shape = a["blocks"].shape
    require(policy.get("sites"), "empty site policy")
    errors, counts = [], {}

    def block(p):
        i = tuple(x - o for x, o in zip(p, origin))
        require(all(0 <= j < s for j, s in zip(i, shape)) and a["surveyed"][i],
                f"unmeasured site or neighbor: {p}")
        return str(a["palette"][a["blocks"][i]])

    def has_standing_space(front):
        for depth in (1, 2, 3):
            floor = (front[0], front[1]-depth, front[2])
            if floor in nodes and all(not block(shift(floor, 4, h)) for h in range(max(depth, 2))):
                return True
        return False

    def box(b):
        require(len(b) == 6 and all(type(t) is int for t in b)
                and all(b[i] <= b[i+3] for i in range(3)), "invalid box")
        for x in range(b[0], b[3]+1):
            for y in range(b[1], b[4]+1):
                for z in range(b[2], b[5]+1):
                    yield x, y, z

    for site in policy["sites"]:
        label, kind = site["name"], site["kind"]
        require(label and label not in counts, "empty or duplicate site")
        counts[label] = 0

        def fail(reason, p):
            errors.append({"site": label, "reason": reason, "xyz": p})

        if kind == "grade":
            seen = set()
            for row in site["surfaces"]:
                require(len(row) == 4 and all(type(i) is int for i in row), "expected [x,y,z,H]")
                p, h = tuple(row[:3]), row[3]
                require(p not in seen and h in (2*p[1]+1, 2*p[1]+2), "duplicate or invalid grade")
                seen.add(p)
                s = block(p)
                name = s.split(" ")[0]
                lower = name.endswith("_slab") and '"minecraft:vertical_half"="bottom"' in s
                upper = name.endswith("_slab") and '"minecraft:vertical_half"="top"' in s
                if not (lower or upper or full_cube(name)) or 2*p[1]+2-int(lower) != h:
                    fail("grade", p)
                if p not in nodes or block(shift(p, 4)) or block(shift(p, 4, 1)):
                    fail("lost_or_obstructed", p)
            require(seen, "grade missing")
            counts[label] = len(seen)
        elif kind == "hangers":
            # Include retained fixtures whose supports changed in this revision.
            seen = set()
            for xyz in site["fixtures"]:
                require(len(xyz) == 3 and all(type(i) is int for i in xyz), "bad fixture")
                p = tuple(xyz)
                require(p not in seen, "duplicate hanger")
                seen.add(p)
                if block(p) != 'lantern ["hanging"=true]':
                    fail("missing_hanging_lantern", p)
                top = shift(p, 4)
                if block(top).split(" ")[0] not in site["anchors"]:
                    fail("unapproved_lamp_anchor", top)
            require(seen and site["anchors"], "empty hangers rule")
            counts[label] = len(seen)
        elif kind == "storage":
            for p in box(site["box"]):
                s = block(p)
                if s.split(" ")[0] != "barrel":
                    continue
                counts[label] += 1
                m = re.search(r'"facing_direction"=(\d+)', s)
                face = FRONT.get(int(m[1])) if m else None
                if face is None:
                    fail("horizontal_face_required", p)
                    continue
                front = shift(p, face)
                if not has_standing_space(front):
                    fail("no_access_at_front", p)
            if counts[label] != site["expected"]:
                fail("storage_count", site["box"][:3])
        elif kind == "planting":
            leaves = set()
            for p in box(site["box"]):
                s = block(p)
                if s.split(" ")[0] not in site["species"]:
                    continue
                leaves.add(p)
                if '"persistent_bit"=true' not in s:
                    fail("leaf_state", p)
                if block(shift(p, 5)).split(" ")[0] not in site["substrate"] + site["species"]:
                    fail("unsupported_plant", p)
            counts[label] = len(leaves)
            sizes = []
            while leaves:
                component = [min(leaves)]
                leaves.remove(component[0])
                for p in component:
                    for side in range(6):
                        q = shift(p, side)
                        if q in leaves:
                            component.append(q)
                            leaves.remove(q)
                sizes.append(len(component))
                if len(component) < site["min_size"]:
                    fail("isolated_plant", component[0])
            if not (site["min_groups"] <= len(sizes) <= site["max_groups"]):
                fail("group_count", site["box"][:3])
        else:
            raise ValueError(f"unknown rule: {kind}")
    for obj in surface["fixtures"]["sealed"]:
        if obj["category"] == "container":
            errors.append({"site": "global", "reason": "sealed_storage", "xyz": obj["xyz"]})
    return {"model_sha256": digest, "counts": counts, "errors": errors, "review": surface}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("model", "walk", "policy"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    try:
        result = check(*load(args.model), *(json.loads(path.read_text(encoding="utf-8"))
                                           for path in (args.walk, args.policy)))
    except (OSError, EOFError, KeyError, TypeError, ValueError, AttributeError, zipfile.BadZipFile) as exc:
        print(json.dumps({"invalid": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(result["errors"]))


if __name__ == "__main__":
    sys.exit(main())
