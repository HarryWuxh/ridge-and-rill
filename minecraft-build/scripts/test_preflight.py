"""Synthetic fixtures only. Run: python3 -B -m unittest discover -s scripts."""
import argparse
from pathlib import Path
import tempfile
import unittest

import numpy as np

import preflight


BOTTOM = 'stone_brick_slab ["minecraft:vertical_half"="bottom"]'
TOP = 'stone_brick_slab ["minecraft:vertical_half"="top"]'


def xyz(values):
    return np.array(values).reshape(-1, 1, 1)


class TestPreflight(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.args = argparse.Namespace(model=root/"plan.npz", observed=root/"obs.npz",
                                      expect_sha256=None, box=[-2, 8, 1, 1, 8, 1], readback=False)
        self.plan = dict(origin=[-3, 8, 1], surveyed=xyz([True]*5),
                         palette=["", "stone", BOTTOM, TOP],
                         base=xyz([0, 1, 0, 0, 1]), blocks=xyz([1, 2, 1, 0, 1]),
                         base_lights=xyz([0, 0, 5, 0, 0]), light_levels=xyz([0, 0, 0, 7, 0]),
                         changed=xyz([True, True, True, False, False]),
                         light_changed=xyz([False, False, True, True, False]))
        self.obs = dict(origin=[-2, 8, 1], surveyed=xyz([True]*4),
                        palette=["", TOP, "stone", BOTTOM, "barrel"],
                        blocks=xyz([3, 0, 0, 2]), light_levels=xyz([0, 5, 7, 0]))

    def check(self):
        np.savez(self.args.model, **self.plan)
        np.savez(self.args.observed, **self.obs)
        return preflight.run(self.args)

    def test_scoped_palette_offset_and_light_union(self):
        r = self.check()
        self.assertEqual((r["delta_union"], r["outside_box_delta"]), (4, 1))
        self.assertEqual(r["counts"], dict(already=2, pending=1, unchanged=1,
                                           conflict=0, context_drift=0, unknown=0))
        self.assertEqual(r["first_xyz"]["pending"], [-1, 8, 1])
        self.assertEqual(r["blockers"], [])
        self.args.readback = True
        self.assertEqual(self.check()["blockers"], ["pending"])
        self.obs.update(blocks=xyz([3, 2, 0, 2]), light_levels=xyz([0, 0, 7, 0]))
        self.assertEqual(self.check()["blockers"], [])

    def test_top_slab_is_not_bottom_and_neighbor_is_protected(self):
        self.obs["blocks"] = xyz([1, 0, 0, 4])
        r = self.check()
        self.assertEqual(r["blockers"], ["conflict", "context_drift"])
        self.assertEqual(r["first_xyz"]["conflict"], [-2, 8, 1])

    def test_missing_light_is_neither_original_nor_target_when_solid_pending(self):
        self.obs["light_levels"] = xyz([0, 0, 0, 0])
        r = self.check()
        self.assertEqual(r["counts"]["conflict"], 1)
        self.assertEqual(r["first_xyz"]["pending"], [0, 8, 1])

    def test_unseen_delta_and_context_are_unknown(self):
        self.obs["surveyed"][[0, 3]] = False
        r = self.check()
        self.assertEqual(r["blockers"], ["unknown"])
        self.assertEqual((r["counts"]["unknown"], r["unknown_delta"]), (2, 1))

    def test_integrity_errors(self):
        for key, value in (("base", xyz([0, 1, 0, 0, 4])),
                           ("surveyed", xyz([False]*5)), ("changed", xyz([True]*5)),
                           ("light_changed", xyz([False]*5)), ("palette", ["", "stone", TOP, TOP]),
                           ("light_levels", xyz([0, 0, 0, 16, 0])), ("base_lights", xyz([0, 1, 5, 0, 0])),
                           ("blocks", xyz([1, 2])), ("origin", [1.5, 8, 1])):
            with self.subTest(key=key), self.assertRaises(ValueError):
                np.savez(self.args.model, **{**self.plan, key: value})
                preflight.load(self.args.model)

    def test_bounds_and_identity(self):
        self.args.expect_sha256 = "wrong"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.check()
        self.args.expect_sha256 = None
        self.args.box[0] = -3
        with self.assertRaisesRegex(ValueError, "outside"):
            self.check()
        with self.assertRaisesRegex(ValueError, "independent"):
            preflight.load(self.args.model, observation=True)


if __name__ == "__main__":
    unittest.main()
