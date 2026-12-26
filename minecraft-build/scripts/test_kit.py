"""Synthetic fixtures only. No project, game session or network required."""

import json
import tempfile
import unittest
from copy import deepcopy
from itertools import product
from pathlib import Path

from kit import (
    ASSETS,
    DIR,
    compile_plan,
    library,
    orient,
    read,
    solo,
    transform,
    validate_structure,
    validate_walk,
    verify,
)


def scene(key):
    return read(ASSETS / "scenes" / (key + ".json"))


class Kit(unittest.TestCase):
    def test_reference_and_shape_classes(self):
        index = (ASSETS.parent / "references/projects.md").read_text(encoding="utf-8")
        palettes = read(ASSETS / "palettes.json")
        for key, p in library().items():
            self.assertIn(f"| {p['ref']} |", index, key)
            self.assertTrue(p["feet"] and p["boxes"] and p["ports"] and p["walk"])
        for theme, p in palettes.items():
            self.assertEqual(p.keys(), palettes["highland"].keys())
            for k in ("stair", "woodstair", "tile"):
                self.assertTrue(p[k].endswith("_stairs"), theme)
            for k in ("cap", "desk", "half", "crest"):
                self.assertTrue(p[k].endswith("_slab"), theme)

    def test_compose_orthogonal_turn_and_independent_landings(self):
        design = compile_plan(scene("corner"))
        self.assertEqual(design["open_ports"], ["south.hiE", "south.loE", "west.hiW", "west.loW"])
        self.assertEqual(len(design["components"]), 2)
        bad = scene("corner")
        bad["routes"].append(["west.hiW", "south.loE"])
        with self.assertRaisesRegex(ValueError, "disconnected"):
            compile_plan(bad)
        bad = scene("corner")
        bad["links"][0][1] = "corner.hiS"
        with self.assertRaisesRegex(ValueError, "secondary join"):
            compile_plan(bad)

    def test_independent_landing_heights(self):
        plan = compile_plan(scene("crossing"))
        self.assertEqual(plan["ports"]["bank.low"][0], (2, 4, 0))
        self.assertEqual(plan["ports"]["walk.out"][0], (30, 7, 11))
        band = {(x, z): h for x, y, z, h in plan["walk"]}
        for x in (1, 2, 3):
            self.assertEqual([band[x, z] for z in range(9)], [10, 10, 11, 12, 13, 14, 15, 16, 16])
        self.assertTrue(all(band[x, z] == 16 for x in range(5, 31) for z in (10, 11, 12)))
        self.assertTrue(all((x, 0, z) in plan["clear"] for x in range(7, 18) for z in range(9, 14)))

    def test_assumptions_not_observations(self):
        self.assertEqual(compile_plan(solo("library"))["foundation"], "unverified")
        self.assertEqual(compile_plan(scene("exhibit"))["foundation"], "declared")

    def test_wrong_port_and_deck_conflict(self):
        bad = scene("crossing")
        bad["parts"][1]["turn"] = 180
        with self.assertRaisesRegex(ValueError, "port conflict"):
            compile_plan(bad)
        bad = solo("bend")
        bad["parts"].append({"part": "bend", "key": "second", "at": [0, 0, 0]})
        with self.assertRaisesRegex(ValueError, "overlap"):
            compile_plan(bad)

    def test_bounds_keep_and_bearing(self):
        for key, value, error in [
            ("keep", [[8, 7, 10, 8, 7, 10]], "protected"),
            ("bounds", [0, -1, 0, 29, 30, 30], "out of bounds"),
            ("ground", [], "missing ground"),
            ("ground", [[0, -1, 0, 32, 8, 19]], "terrain intersects"),
        ]:
            with self.subTest(key=key, error=error), self.assertRaisesRegex(ValueError, error):
                compile_plan(scene("crossing") | {key: value})

    def test_patch_does_not_weaken_reserved_volume(self):
        parts = library()
        parts["viaduct"]["boxes"].append(["base", 7, 1, 1, 7, 1, 1])
        with self.assertRaisesRegex(ValueError, "reserved air"):
            compile_plan(solo("viaduct"), parts)
        self.assertIn((7, 1, 1), compile_plan(solo("viaduct"))["clear"])

    def test_known_bad_roof_and_basin(self):
        parts = library()
        parts["stable"]["boxes"] = [
            row
            for row in parts["stable"]["boxes"]
            if row[:3] != ["plank", 2, 6] and row[:3] != ["plank", 8, 6]
        ]
        with self.assertRaisesRegex(ValueError, "floating component"):
            compile_plan(solo("stable"), parts)
        parts = library()
        parts["cistern"]["boxes"].remove(["accent", 5, 1, 2, 5, 1, 2])
        with self.assertRaisesRegex(ValueError, "open basin"):
            compile_plan(solo("cistern"), parts)

    def test_same_count_different_contacts(self):
        blocks = {(0, 0, 0): "base", (1, 0, 0): "cap:top", (2, 0, 0): "cap:top"}
        validate_structure(blocks, {(0, -1, 0)})
        blocks[2, 0, 0] = "cap:bottom"
        with self.assertRaisesRegex(ValueError, "floating component"):
            validate_structure(blocks, {(0, -1, 0)})

    def test_hanging_lantern_needs_contact(self):
        bad = {
            (0, 0, 0): "base",
            (0, 1, 0): "base",
            (0, 2, 0): "base",
            (1, 2, 0): "cap:top",
            (1, 1, 0): "lamp:hang",
        }
        with self.assertRaisesRegex(ValueError, "fixture contact"):
            validate_structure(bad, {(0, -1, 0)})
        bad[1, 2, 0] = "cap:bottom"
        validate_structure(bad, {(0, -1, 0)})

    def test_width_not_just_centreline(self):
        walk = {(x, 0, 0): 2 for x in (-1, 0, 1)}
        ports = {"start": ((0, 0, 0), "N", 3)}
        b = {p: "base" for p in walk}
        b[1, 0, 0] = "cap:bottom"
        with self.assertRaisesRegex(ValueError, "floor height"):
            validate_walk(b, walk, ports)
        b[1, 0, 0] = "base"
        b[-1, 2, 0] = "lamp"
        with self.assertRaisesRegex(ValueError, "headroom"):
            validate_walk(b, walk, ports)

    def test_direction_not_integer_addition(self):
        self.assertEqual(orient("stair:E:top", 90, True), "stair:N:top")
        self.assertEqual(transform((-2, 4, 7), 90, True), (-7, 4, 2))
        for face in DIR:
            t = f"tile:{face}:bottom"
            s = t
            for _ in range(4):
                s = orient(s, 90, False)
            self.assertEqual(s, t)
            self.assertEqual(orient(orient(s, 0, True), 0, True), t)

    def test_custom_build_in_empty_site(self):
        p = {
            "id": "porch",
            "title": "Landing",
            "use": "Passage",
            "ref": "original",
            "ports": {"in": [1, 0, 0, "N", 3], "out": [1, 0, 1, "S", 3]},
            "walk": [[0, 0, 0, 2, 1, 2]],
            "feet": [[0, 0, 0, 2, 1]],
            "boxes": [["base", 0, 0, 0, 2, 0, 1]],
        }
        req = solo("porch") | {"custom": [p], "materials": {"base": "bricks"}}
        a = compile_plan(req)
        self.assertEqual(len(a["blocks"]), 6)
        self.assertEqual(a["palette"]["base"], "bricks")
        with self.assertRaisesRegex(ValueError, "shape class mismatch"):
            compile_plan(req | {"materials": {"base": "oak_slab"}})
        with self.assertRaises(KeyError):
            compile_plan(solo("porch"))

    def test_roundtrip_and_negative_controls(self):
        baseline = compile_plan(solo("gallery"))
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "test.json"
            out.write_text(json.dumps(baseline))
            result = read(out)
        self.assertFalse(verify(baseline, result))
        result["blocks"].append([*baseline["clear"][0], "base"])
        self.assertEqual(verify(baseline, result), [["blocked", baseline["clear"][0]]])
        result = deepcopy(baseline)
        result["blocks"][0][-1] = "roof"
        self.assertEqual(verify(baseline, result)[0][0], "material")
        self.assertFalse(verify(baseline, compile_plan(solo("gallery"))))

    def test_multiple_project_free_variants(self):
        src = library()
        for name, mirror, turn in product(src, [False, True], [0, 90, 180, 270]):
            with self.subTest(name=name, turn=turn, mirror=mirror):
                result = compile_plan(solo(name, turn=turn, mirror=mirror), src)
                self.assertTrue(result["support_below"] and result["components"])


if __name__ == "__main__":
    unittest.main()
