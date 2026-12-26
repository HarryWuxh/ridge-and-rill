import unittest

import numpy as np
from site_gate import check, clearance_failures


class Gate(unittest.TestCase):
    def setUp(self):
        self.b = np.zeros((6, 6, 6), int)
        self.b[:, 0, :] = 1
        self.a = dict(blocks=self.b, surveyed=np.ones_like(self.b, bool),
                      changed=np.zeros_like(self.b, bool), origin=np.zeros(3, int),
                      palette=["", "stone", 'barrel ["facing_direction"=5]',
                               'azalea_leaves ["persistent_bit"=true]', "azalea_leaves",
                               'stone_slab ["minecraft:vertical_half"="bottom"]'])
        self.walk = {"model_sha256": "hash", "floor_xyz": [[3, 0, 2], [4, 0, 3]]}

    def failures(self, **site):
        r = check(self.a, "hash", self.walk, {"sites": [dict(name="site", **site)]})
        return {row["reason"] for row in r["errors"]}

    def test_lost_node_not_hidden_by_rebuilt_walk(self):
        grade = dict(kind="grade", surfaces=[[3, 0, 2, 2]])
        self.assertFalse(self.failures(**grade))
        self.walk["floor_xyz"].pop(0)
        self.assertEqual(self.failures(**grade), {"lost_or_obstructed"})
        self.b[3, 0, 2] = 5
        self.assertIn("grade", self.failures(**grade))

    def test_retained_lamp_can_drop_when_only_anchor_changes(self):
        rule = dict(kind="hangers", fixtures=[[1, 2, 1]], anchors=["stone"])
        self.a["palette"].extend(['lantern ["hanging"=true]',
                                  'stone_brick_stairs ["upside_down_bit"=true]'])
        self.b[1, 2:4, 1] = [6, 1]
        self.assertFalse(self.failures(**rule))
        self.a["changed"][1, 3, 1] = True
        self.b[1, 3, 1] = 7
        self.assertIn("unapproved_lamp_anchor", self.failures(**rule))
        self.b[1, 2, 1] = 0
        self.assertIn("missing_hanging_lantern", self.failures(**rule))

    def test_actual_headroom_includes_unedited_ground_cover(self):
        floor = [(3, 0, 2)]
        goal = lambda p: "air" if p[1] == 1 else "light_block_9"
        actual = lambda p: "leaf_litter" if p[1] == 1 else "light_block_9"
        self.assertEqual(clearance_failures(floor, goal, actual),
                         [{"xyz": (3, 1, 2), "actual": "leaf_litter"}])
        self.assertFalse(clearance_failures(floor, goal, goal))
        with self.assertRaisesRegex(ValueError, "unmeasured"):
            clearance_failures(floor, goal, lambda p: "?")

    def test_stacked_storage_obstruction_and_removal(self):
        rule = dict(kind="storage", expected=3, box=[2, 1, 2, 2, 3, 2])
        self.b[2, 1:4, 2] = 2
        self.assertFalse(self.failures(**rule))
        self.b[3, 1, 2] = 1
        self.assertEqual(self.failures(**rule), {"no_access_at_front"})
        self.b[2, 1:4, 2] = 0
        self.assertEqual(self.failures(**rule), {"storage_count"})

    def test_real_group_with_support_not_diagonal_dots(self):
        rule = dict(kind="planting", species=["azalea_leaves"], substrate=["stone"],
                    min_size=2, min_groups=1, max_groups=1, box=[1, 1, 1, 4, 3, 4])
        self.b[1:3, 1, 2] = 3
        self.assertFalse(self.failures(**rule))
        self.b[3, 2, 2] = 4
        self.assertEqual(self.failures(**rule),
                         {"leaf_state", "unsupported_plant", "isolated_plant", "group_count"})
        self.a["surveyed"][2, 1, 3] = False
        with self.assertRaisesRegex(ValueError, "unmeasured"):
            self.failures(**rule)
