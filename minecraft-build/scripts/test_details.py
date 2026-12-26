import json
import unittest

import numpy as np
from details import (
    attachments,
    catalog,
    connected,
    load_detail,
    place,
    quarter,
    turn,
    validate,
)


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.rows = catalog()

    def test_local_only(self):
        r = self.rows["citadel"]
        a = load_detail(r)
        self.assertNotIn("origin", a)
        self.assertGreater(a["blocks"].size, r["blocks"] + r["clear"])
        self.assertGreater(r["lights"], 0)
        self.assertTrue(any("cherry_leaves" in state for state in a["palette"]))

    def test_direction_and_hinge(self):
        for key, m, n in [
            ("weirdo_direction", 0, 2),
            ("direction", 2, 1),
            ("facing_direction", 4, 2),
            ("ground_sign_direction", 12, 0),
        ]:
            state = "spruce_trapdoor" if key == "direction" else "block"
            self.assertEqual(quarter(f'{state} ["{key}"={m}]'), f'{state} ["{key}"={n}]')
        self.assertEqual(
            quarter('bed ["direction"=3,"head_piece_bit"=true]'),
            'bed ["direction"=0,"head_piece_bit"=true]',
        )
        self.assertEqual(
            quarter('dark_oak_door ["minecraft:cardinal_direction"="west","door_hinge_bit"=true]'),
            'dark_oak_door ["minecraft:cardinal_direction"="north","door_hinge_bit"=true]',
        )
        with self.assertRaisesRegex(ValueError, "unsupported orientation"):
            quarter('odd ["rotation"=0]')

    def test_one_way_asymmetric_turn(self):
        m = np.zeros((3, 4, 7), dtype=int)
        m[1, 2, 6] = 1
        b, pivot = turn({"blocks": m}, [2, 0, 1])
        self.assertEqual(pivot, [5, 0, 2])
        self.assertEqual(b["blocks"][0, 2, 1], 1)

    def test_place_ports(self):
        r = self.rows["span"]
        at = np.array([9, 17, -4])
        p = place(r, at, 90)
        np.testing.assert_array_equal(p["origin"] + p["anchor"], at)
        ports = json.loads(str(p["ports_json"]))
        self.assertEqual([k["outward"] for k in ports], ["north", "south"])
        for item in ports:
            loc = tuple(item["point"] - p["origin"])
            self.assertEqual(p["palette"][p["blocks"][loc]], item["state"])

    def test_reject_buried_threshold(self):
        r = self.rows["inn"]
        a = load_detail(r)
        x, y, z = r["ports"][0]["point"]
        a["blocks"][x, y + 1, z] = a["blocks"][x, y, z]
        a["clear"][x, y + 1, z] = False
        a["light_levels"][x, y + 1, z] = 0
        r.update(
            blocks=int(np.count_nonzero(a["blocks"])),
            clear=int(a["clear"].sum()),
            lights=int(np.count_nonzero(a["light_levels"])),
        )
        with self.assertRaisesRegex(ValueError, "port"):
            validate(r, a)

    def test_bed_halves(self):
        a = load_detail(self.rows["bedchamber"])
        a["blocks"][np.array(['head_piece_bit"=true' in s for s in a["palette"]])[a["blocks"]]] = 0
        with self.assertRaisesRegex(ValueError, "bed attachment"):
            attachments(a)

    def test_planter(self):
        a = load_detail(self.rows["bay"])
        a["blocks"][a["blocks"] == a["palette"].tolist().index("dirt")] = 0
        with self.assertRaisesRegex(ValueError, "trapdoor attachment"):
            attachments(a)

    def test_disconnected_fragment(self):
        a = np.zeros((5, 5, 5), dtype=int)
        a[1, 1, 1] = a[2, 2, 2] = 1
        with self.assertRaisesRegex(ValueError, "disconnected"):
            connected(a)

    def test_light_not_a_solid(self):
        r = self.rows["citadel"]
        a = load_detail(r)
        x = tuple(np.argwhere(a["light_levels"] > 0)[0])
        a["clear"][x] = False
        with self.assertRaisesRegex(ValueError, "overlap"):
            validate(r, a)

    def test_no_geometry_only_rotation(self):
        with self.assertRaisesRegex(ValueError, "quarter turns"):
            place(self.rows["stacks"], [1, 2, 3], 45)
