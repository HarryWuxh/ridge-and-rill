"""Regression fixtures for multi-level walking surfaces, without world data."""
import unittest
import numpy as np

from surface_audit import analyze, fixtures, profiles


class TestSurfaceAudit(unittest.TestCase):
    def setUp(self):
        self.a = {
            "origin": np.array([-3, 10, 4]),
            "surveyed": np.ones((5, 6, 3), dtype=bool),
            "changed": np.zeros((5, 6, 3), dtype=bool),
            "blocks": np.zeros((5, 6, 3), dtype="uint16"),
            "palette": np.array(["", "quartz_bricks", 'smooth_quartz_slab ["minecraft:vertical_half"="bottom"]',
                                 "barrel", "stone_brick_stairs", "glass_pane", "andesite_slab",
                                 'stone_brick_slab ["minecraft:vertical_half"="top"]']),
        }

    def test_alternation_but_not_slope_or_flat_upside_slab(self):
        walk = {"model_sha256": "m", "floor_xyz": [[i-3, 10+i%2, 5] for i in range(5)]}
        for i in range(5):
            self.a["blocks"][i,i%2,1] = 1+i%2
        report = analyze(self.a, "m", walk)
        self.assertEqual([(t["length"],t["H"]) for t in report["alternating"]], [(5,(22,23))])
        self.assertFalse(profiles({(i, i//2, 0): i+2 for i in range(8)})["alternating"])
        self.a["blocks"][:,0,1] = [1,7,1,7,1]
        for p in walk["floor_xyz"]:
            p[1] = 10
        self.assertFalse(analyze(self.a, "m", walk)["alternating"])

    def test_one_dip_no_phantom_pit_at_open_edge(self):
        grid = {(x,0,z): 3 for x in range(3) for z in range(3)}
        grid[1,0,1] = 2
        self.assertEqual(profiles(grid)["extrema"][0]["kind"], "dip")
        grid[1,0,1] = 4
        self.assertEqual(profiles(grid)["extrema"][0]["kind"], "peak")
        del grid[1,0,0]
        self.assertFalse(profiles(grid)["extrema"])

    def test_floor_identity_unresolved_and_stairs(self):
        self.a["blocks"][0:2,0,1] = [6,4]
        walk = {"model_sha256": "m","floor_xyz":[[-3,10,5],[-2,10,5]]}
        result = analyze(self.a, "m", walk)
        self.assertEqual(result["unresolved_slabs"], [(-3,10,5)])
        self.assertEqual(result["excluded_stairs"], 1)
        with self.assertRaisesRegex(ValueError, "model"):
            analyze(self.a, "other", walk)
        walk["floor_xyz"] = [[-4,10,5]]
        with self.assertRaisesRegex(ValueError, "outside"):
            analyze(self.a, "m", walk)
        walk["floor_xyz"] = [[-3,10,4]]
        with self.assertRaisesRegex(ValueError, "unknown or air"):
            analyze(self.a, "m", walk)

    def test_unknown_surface_is_not_a_full_height_floor(self):
        self.a["blocks"][0,0,1] = 5
        walk = {"model_sha256": "m", "floor_xyz": [[-3,10,5]]}
        result = analyze(self.a, "m", walk)
        self.assertEqual(result["flat_samples"], 0)
        self.assertEqual(result["unsupported_floors"][0]["token"], "glass_pane")
        walk["floor_xyz"] *= 2
        with self.assertRaisesRegex(ValueError, "duplicate"):
            analyze(self.a, "m", walk)

    def test_six_full_faces_not_one_pane_or_unknown(self):
        self.a["blocks"][:] = 1
        self.a["blocks"][1,1,1] = 3
        self.assertEqual(fixtures(self.a)["sealed"][0]["xyz"], [-2,11,5])
        self.a["blocks"][0,1,1] = 5
        self.assertFalse(fixtures(self.a)["sealed"])
        self.a["blocks"][0,1,1] = 1
        self.a["surveyed"][0,1,1] = False
        result = fixtures(self.a)
        self.assertFalse(result["sealed"])
        self.assertEqual(result["unknown_boundary"], 1)

    def test_no_wraparound_or_cross_storey_join(self):
        self.a["blocks"][:] = 1
        self.a["blocks"][0,1,1] = 3
        self.assertFalse(fixtures(self.a)["sealed"])
        self.assertFalse(profiles({(i, 5*(i%2), 0): 2+i%2 for i in range(7)})["alternating"])


if __name__ == "__main__":
    unittest.main()
