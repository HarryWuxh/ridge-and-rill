"""Offline two-level joint gauges for compatible, straight-ended patrol pieces."""
import argparse
import json
import numpy as np
from details import catalog, place, require

PAIRS = {
    "tower-bay": ("watch", "wall-bay", (("right-low", "left-low"), ("right-high", "left-high"))),
    "step-deck": ("curtain", "lookout", (("low-s", "low-n"), ("high-s", "high-n"))),
}
NORMAL = {"east": (1,0,0), "south": (0,0,1), "west": (-1,0,0), "north": (0,0,-1)}


def mouths(part):
    # Reject unreserved air as well as solid obstructions: otherwise installing
    # the same open-air walk on a new site can leave an obstruction in place.
    entries = json.loads(str(part["ports_json"]))
    result = {}
    for port in entries:
        label = port["name"]
        p = np.array(port["point"])
        n = np.array(NORMAL[port["outward"]])
        lateral = np.array([-n[2], 0, n[0]])
        for i in (-1, 0, 1):
            q = p - part["origin"] + lateral*i
            require((q >= 0).all() and (q+[0,2,0] < part["blocks"].shape).all(), label+": outside")
            x, y, z = q
            require(part["palette"][part["blocks"][x,y,z]] in {"stone_bricks", "polished_andesite"}, label+": floor")
            require(part["clear"][x,y+1:y+3,z].all() and not part["blocks"][x,y+1:y+3,z].any(),
                    label+": clearance")
        require(label not in result, "duplicate joint")
        result[label] = (p, n)
    return result


def offset(left, right, links):
    a, b = mouths(left), mouths(right)
    shifts = []
    for u, v in links:
        p, n = a[u]
        q, back = b[v]
        require(np.array_equal(n, -back), "orientation")
        shifts.append(p+n-q)
    require(len(shifts)==2 and np.array_equal(*shifts), "levels disagree")
    start = right["origin"] + shifts[0]
    end = start + right["blocks"].shape
    require(np.any((end <= left["origin"]) | (start >= left["origin"]+left["blocks"].shape)),
            "overlapping envelopes")
    return shifts[0]


def compose(pair, angle, anchor):
    first, second, links = PAIRS[pair]
    assets = catalog()
    a = place(assets[first], anchor, angle)
    b = place(assets[second], [0,0,0], angle)
    at = offset(a, b, links)
    joined = place(assets[second], at, angle)
    require(not offset(a, joined, links).any(), "joint drift after placement")
    return {"first": first, "first_anchor": list(anchor), "second": second, "second_anchor": at.tolist(),
            "turn": angle, "interfaces": links, "width": 3, "headroom": 2, "offline": True}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("pair", choices=PAIRS)
    cli.add_argument("--turn", type=int, default=0, choices=(0,90,180,270))
    cli.add_argument("--at", nargs=3, type=int, default=[0,0,0])
    args = cli.parse_args()
    print(json.dumps(compose(args.pair, args.turn, args.at), indent=2))
