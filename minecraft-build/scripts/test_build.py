import json
import sys
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path
import build
import layers


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lib = build.library()

    def test_safety(self):
        for bad in [
            "air",
            "stone replace",
            "tnt",
            'quartz ["x"=true] run fill',
            "command_block",
            'stone ["x"=1,"x"=2]',
        ]:
            with self.assertRaises(ValueError):
                build.block(bad)
        self.assertEqual(build.block("bricks")[0], "brick_block")
        self.assertEqual(build.block("chain")[0], "iron_chain")
        self.assertTrue(
            all(
                v[0] not in ("water", "flowing_water", "bricks", "chain")
                for m in self.lib.values()
                for pal in m["palette"]
                for v in pal
            )
        )
        for cells in [
            [[0, 0, 0, "stone"]],
            [[0, 0, 0, "stone"], [0, 0, 0, -1]],
            [[0, 0, 0, "stone"], [1, -1, 0, -2]],
        ]:
            with self.assertRaises(ValueError):
                build.compile_model("bad", cells, "x")
        with self.assertRaises(ValueError):
            build.plan("inn", self.lib["inn"], [10, 310, 0], 90)

    def test_pack(self):
        with zipfile.ZipFile(build.PACK) as pack:
            self.assertEqual(
                set(pack.namelist()),
                {"scripts/main.js", "scripts/library.js", "manifest.json", "LICENSE.txt", "NOTICE.txt"},
            )
            self.assertEqual(pack.read("LICENSE.txt"), (build.ROOT / "LICENSE").read_bytes())
            self.assertEqual(pack.read("NOTICE.txt"), (build.ROOT / "NOTICE.md").read_bytes())
            m = json.loads(pack.read("manifest.json"))
            self.assertEqual(m["modules"][1]["entry"], "scripts/main.js")
            self.assertEqual(
                m["dependencies"], [{"module_name": "@minecraft/server", "version": "2.3.0"}]
            )
            self.assertEqual(pack.read("scripts/main.js"), (build.HERE / "bedrock.js").read_bytes())
            self.assertEqual(len({m["header"]["uuid"], *[i["uuid"] for i in m["modules"]]}), 3)

    def test_reference_lookup(self):
        output = subprocess.check_output(
            [
                sys.executable, "-I", "-S", "-B", str(build.HERE / "build.py"),
                "reference", "island-home", "garrison", "island-home",
            ]
        )
        home, camp = json.loads(output)
        self.assertEqual(home["size"], [11, 14, 11])
        self.assertEqual(home["layers"], "assets/island-home.html")
        self.assertEqual(camp["size"], [87, 69, 58])
        self.assertNotIn("layers", camp)
        self.assertIn("section", camp["views"])
        with self.assertRaises(ValueError):
            build.references(["island-home", "not-a-model"])

    def test_reference_coverage(self):
        rows = (build.ROOT / "references/find.md").read_text(encoding="utf-8").splitlines()
        columns = [row.split("|")[2].strip() for row in rows if row.startswith("| ")]
        ids = [name for column in columns[2:] for name in column.split(" · ")]
        self.assertEqual(set(ids), set(self.lib))
        for item in build.references(ids):
            self.assertIn("main", item["views"])
            for path in item["views"].values():
                self.assertTrue((build.ROOT / path).is_file(), path)
                self.assertTrue(Path(path).name.startswith(item["id"] + "-"), path)

    def test_hand_building(self):
        home = (build.ROOT / "assets/island-home.html").read_text(encoding="utf-8")
        self.assertEqual(home, layers.sheet("island-home"))
        self.assertEqual(home.count('class="support">F'), 88)
        self.assertEqual(home.count('class="light">'), 5)
        self.assertEqual(home.count('<section'), 15)
        self.assertIn("data:image/webp;base64,", home)
        self.assertNotIn("<script", home)
        rotated = layers.sheet("water-niche", 90)
        self.assertEqual(rotated.count('class="wet">W'), 12)
        self.assertNotIn("data:image", rotated)
        self.assertIn('高端向西', layers.describe(["spruce_stairs", {"weirdo_direction": 1}, 0]))

    def test_independent_custom_build(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "test.mcpack"
            cli = [
                sys.executable,
                "-I",
                "-S",
                "-B",
                str(build.HERE / "build.py"),
                "pack",
                "--model",
                str(build.ROOT / "assets/sample.json"),
                "--out",
                str(out),
            ]
            subprocess.run(cli, cwd=td, check=True, capture_output=True)
            self.assertNotEqual(subprocess.run(cli, cwd=td, capture_output=True).returncode, 0)
            model = build.library(out)["bench"]
            p = build.plan("bench", model, [20, 64, 5], 90)
            self.assertEqual(build.summary(p)["writes"], 5)
            self.assertEqual(p["palette"][0][1]["weirdo_direction"], 2)

    def test_archive_placements(self):
        import details
        import numpy as np

        for name, row in details.catalog().items():
            m = self.lib[name]
            self.assertEqual(m["source"], row["sha256"])
            self.assertEqual(m["ports"], row["ports"])
            for angle in [0, 90, 180, 270]:
                at = [-451, 92, 55]
                a = details.place(row, at, angle)
                p = build.plan(name, m, at, angle)
                cells = np.asarray(p["cells"])
                xyz = cells[:, :3] - a["origin"]
                idx = cells[:, 3]
                self.assertEqual(len(set(map(tuple, p["cells"]))), len(cells))
                # Reconstruct the exported masks independently in the rotated archive frame.
                grid = np.full_like(a["blocks"], -99, dtype=np.int32)
                main = (idx != -2) & (idx != -3)
                grid[tuple(xyz[main].T)] = idx[main]
                self.assertEqual(int((grid != -99).sum()), int(main.sum()))
                expected = np.full_like(grid, -99)
                expected[a["clear"]] = -1
                mapping = {build.encode(v): i for i, v in enumerate(p["palette"])}
                lut = [-99]
                for state in a["palette"][1:]:
                    lut.append(
                        -4
                        if state in ("flowing_water", "water")
                        else mapping[build.encode(build.block(state))]
                    )
                mask = a["blocks"] > 0
                expected[mask] = np.take(lut, a["blocks"][mask])
                for lev in np.unique(a["light_levels"]):
                    if lev:
                        expected[a["light_levels"] == lev] = mapping[
                            build.encode(build.block(f"light_block_{lev}"))
                        ]
                self.assertTrue(np.array_equal(grid, expected), (name, angle))
                floor = set(map(tuple, xyz[idx == -2]))
                self.assertEqual(
                    floor, {(x, -1, z) for x, z in zip(*a["bearing"][:, 0, :].nonzero())}
                )
                self.assertEqual(bool((idx == -3).any()), name == "chandelier")


def js_test():
    lib = build.library()
    names = ("inlay", "cottage", "inn", "chandelier", "cascade", "garrison",
             "court-arch", "court-axis", "stair-shop", "upper-walk", "water-niche",
             "market", "orchard-seat", "cart-bay", "field-step", "turn-inlay",
             "half-link", "trail-rest", "island-home")
    cases = [
        build.plan(n, lib[n], [13, 99, -56], a)
        for n in names
        for a in ((0, 90, 180, 270) if n in ("inlay", "cottage") else (90,))
    ]
    with zipfile.ZipFile(build.PACK) as z:
        data = {
            "main": z.read("scripts/main.js").decode(),
            "library": z.read("scripts/library.js").decode(),
            "cases": cases,
        }
    subprocess.run(
        ["node", "--experimental-vm-modules", str(build.HERE / "test_runtime.mjs")],
        input=build.encode(data).encode(),
        check=True,
        timeout=90,
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["--runtime"]:
        js_test()
    else:
        unittest.main()
