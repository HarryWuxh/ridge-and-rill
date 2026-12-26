import unittest

import numpy as np
from details import catalog, place
from joins import compose, mouths, offset, PAIRS


class PatrolInterfaces(unittest.TestCase):
    def test_two_decks_rotate_together(self):
        for turn in (0, 90, 180, 270):
            for pair in PAIRS:
                with self.subTest(pair=pair, turn=turn):
                    result = compose(pair, turn, [7, 4, -2])
                    self.assertEqual(len(result["interfaces"]), 2)
                    self.assertNotEqual(result["first_anchor"], result["second_anchor"])
            self.assertTrue(mouths(place(catalog()["wall-corner"], [0, 0, 0], turn)))

    def test_clearance_side_and_middle(self):
        for dx in (-1, 0, 1):
            a = place(catalog()["watch"], [0, 0, 0])
            p, n = mouths(a)["right-high"]
            q = p - a["origin"] + np.array([-n[2], 0, n[0]])*dx
            for height in (1, 2):
                at = tuple(q+[0, height, 0])
                a["clear"][at] = False
                with self.assertRaisesRegex(ValueError, "clearance"):
                    mouths(a)
                a["clear"][at] = True
                a["blocks"][at] = a["blocks"][tuple(q)]
                with self.assertRaisesRegex(ValueError, "clearance"):
                    mouths(a)
                a["blocks"][at] = 0

    def test_mismatch_and_wrong_face(self):
        x, y, links = PAIRS["tower-bay"]
        first = place(catalog()[x], [0, 0, 0])
        second = place(catalog()[y], [0, 0, 0], 90)
        with self.assertRaisesRegex(ValueError, "orientation"):
            offset(first, second, links)
        second = place(catalog()[y], [0, 0, 0])
        with self.assertRaisesRegex(ValueError, "levels disagree"):
            offset(first, second, (links[0], (links[1][0], links[0][1])))
        p, _ = mouths(second)["left-low"]
        second["blocks"][tuple(p-second["origin"])] = 0
        with self.assertRaisesRegex(ValueError, "floor"):
            mouths(second)
