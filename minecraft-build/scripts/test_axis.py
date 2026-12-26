import unittest

import numpy as np
from axis import bays, check
from details import catalog, load_detail, turn


def sample(key):
    a = load_detail(catalog()[key])
    a["origin"] = np.zeros(3, dtype=int)
    return a


class AxisTests(unittest.TestCase):
    def test_three_bays_share_end_piers(self):
        a = sample("court-arch")
        plan = bays(28, 3, minimum=8)
        self.assertEqual(plan["piers"], [[0, 0], [9, 9], [18, 18], [27, 27]])
        self.assertEqual(plan["openings"][1], [10, 17])
        self.assertEqual(plan["center"], 13.5)
        self.assertEqual(bays(30, 3)["end_margin_each"], 1)
        for key in ("blocks", "clear", "bearing", "light_levels"):
            np.testing.assert_array_equal(a[key][0], a[key][-1])
        with self.assertRaisesRegex(ValueError, "no equal bays"):
            bays(29, 3, minimum=8)
        with self.assertRaisesRegex(ValueError, "no equal bays"):
            bays(20, 2)

    def test_mirror_pairs_after_turn(self):
        for k, axis in (("court-axis", "z"), ("water-niche", "z"),
                        ("court-arch", "x"), ("upper-walk", "x"),
                        ("turn-inlay", "x"), ("turn-inlay", "z")):
            a = sample(k)
            for _ in range(4):
                self.assertEqual(check(a, axis)["mismatches"], 0, k)
                a, _ = turn({key: v for key, v in a.items() if key != "origin"}, [0, 0, 0])
                a["origin"] = np.zeros(3, dtype=int)
                axis = "z" if axis == "x" else "x"

    def test_same_count_wrong_lane(self):
        a = sample("court-axis")
        g = a["blocks"]
        g[3, 0, 4], g[3, 0, 3] = g[3, 0, 3], g[3, 0, 4]
        a["origin"] = np.array([-12, 30, 2])
        result = check(a, "z", [-12, 30, 2, 2, 30, 11])
        self.assertEqual(result["block_pairs"], 2)
        self.assertEqual([p["xyz"] for p in result["first"]], [[-9, 30, 5], [-9, 30, 8]])
        a["light_levels"][3, 2, 4] = 14
        self.assertEqual(check(a, "z")["hidden_light_pairs"], 1)
        a["surveyed"] = np.ones_like(g, dtype=bool)
        a["surveyed"][0, 0, 0] = False
        with self.assertRaisesRegex(ValueError, "unmeasured"):
            check(a, "z")

    def test_reversed_stair_and_unsupported_state(self):
        a = sample("court-arch")
        g = a["blocks"]
        g[8, 8, 1] = g[1, 8, 1]
        self.assertEqual(check(a, "x")["mismatches"], 1)
        a["palette"][g[1, 8, 1]] = 'block ["orientation"=1]'
        with self.assertRaisesRegex(ValueError, "unsupported"):
            check(a, "x")

    def test_stair_landing_and_workstations(self):
        a = sample("stair-shop")
        s = a["palette"][a["blocks"]]
        for z in range(1, 17):
            y = min(z, 7) if z <= 9 else z - 2
            for x in range(1, 5):
                if z in (8, 9):
                    self.assertTrue(s[x, y, z].endswith(("planks", "quartz")))
                else:
                    self.assertIn('"weirdo_direction"=2', s[x, y, z])
                    self.assertIn('"upside_down_bit"=false', s[x, y, z])
                self.assertTrue(a["clear"][x, y+1:y+3, z].all())
        self.assertTrue({"smithing_table", "crafting_table", "stonecutter_block", "smoker",
                         "furnace", "anvil"} <= {v.partition(" ")[0] for v in s.flat})

    def test_slope_three_lanes_and_solid_base(self):
        for k, heights in (("half-link", [2, 2, 3, 4, 4, 4]),
                           ("trail-rest", [6, 6, 6, 6, 5, 4, 4, 4, 3, 2, 2])):
            a = sample(k)
            for x, h in enumerate(heights):
                start = 0 if k == "half-link" else (2 if x < 5 else 3)
                for z in range(start, start + 3):
                    col = a["blocks"][x, :, z]
                    y = int(np.flatnonzero(col)[-1])
                    self.assertTrue(col[:y + 1].all() and a["bearing"][x, 0, z])
                    state = a["palette"][col[y]]
                    self.assertEqual(2 * (y + 1) - int('"bottom"' in state), h, (k, x, z))
                    self.assertEqual(int(a["clear"][x, y+1:y+3, z].sum()), 2)
