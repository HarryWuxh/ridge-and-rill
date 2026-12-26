"""Run portable offline regressions. All outputs except stdout/stderr are temporary."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from itertools import product
from pathlib import Path

from kit import ASSETS, compile_plan, library, read, require, solo, verify

ROOT = ASSETS.parent


def package_check():
    links = 0
    for p in ROOT.rglob("*"):
        require(not p.is_symlink(), f"external dependency: {p.name}")
        if p.suffix not in (
            ".md",
            ".yaml",
            ".json",
            ".py",
            ".cc",
            ".html",
            ".go",
            ".mjs",
            ".js",
            ".mod",
        ):
            continue
        text = p.read_text(encoding="utf-8")
        require(
            not re.search(
                r"/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\|(?:^|\s)~/(?:Documents|Desktop)/",
                text,
            ),
            f"machine path in {p.name}",
        )
        if p.suffix == ".md":
            for href in re.findall(r"\]\(([^)#]+)\)", text):
                if "://" in href:
                    continue
                dest = (p.parent / href).resolve()
                require(dest.is_relative_to(ROOT) and dest.exists(), f"bad resource: {href}")
                links += 1
    return links


def exercise():
    parts = library()
    themes = read(ASSETS / "palettes.json")
    require(parts and themes, "empty kit")
    counts = {}
    for name in parts:
        results = set()
        for theme, turn, mirror in product(themes, (0, 90, 180, 270), (False, True)):
            model = compile_plan(solo(name, theme, turn, mirror), parts)
            results.add(
                (
                    len(model["blocks"]),
                    len(model["walk"]),
                    len(model["clear"]),
                    len(model["support_below"]),
                )
            )
        require(len(results) == 1, f"transform count drift: {name}")
        counts[name] = next(iter(results))
    examples = {}
    with tempfile.TemporaryDirectory() as td:
        for path in sorted((ASSETS / "scenes").glob("*.json")):
            plan = compile_plan(read(path), parts)
            file = Path(td) / path.name
            file.write_text(json.dumps(plan, sort_keys=True), encoding="utf-8")
            recovered = read(file)
            require(not verify(plan, recovered), f"serialization: {path.name}")
            examples[path.stem] = {
                "blocks": len(recovered["blocks"]),
                "routes": recovered["components"],
                "sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
            }
    require(examples, "no integration examples")
    return {
        "parts": len(parts),
        "palettes": len(themes),
        "variants": len(parts) * len(themes) * 8,
        "examples": examples,
    }


def check_graphics():
    from atlas import atlas, render
    from PIL import Image, ImageDraw

    # In a northeast elevated view the brightest face is the top.
    tile = Image.new("RGB", (180, 180), "black")
    render(
        ImageDraw.Draw(tile), {"theme": "highland", "blocks": [[0, 0, 0, "base"]]}, (8, 8, 164, 164)
    )
    require(sum(tile.getpixel((90, 40))) > sum(tile.getpixel((90, 130))) > 0, "projection inverted")
    sample = {"theme": "metro", "blocks": [[0, 0, 0, "wall"]], "materials": {"wall": "terracotta"}}
    render(ImageDraw.Draw(tile), sample, (8, 8, 164, 164))
    r, g, b = tile.getpixel((90, 40))
    require(r > g > b, "material override ignored")
    render(ImageDraw.Draw(tile), sample, (8, 8, 164, 164), swatches={"terracotta": "112299"})
    require(tile.getpixel((90, 40))[2] > 120, "custom swatch ignored")
    with Image.open(ASSETS / "studies.png") as img:
        img.load()
        require(img.width > 0 and img.height > 0, "empty atlas")
        current = atlas()
        require(current.size == img.size, "atlas layout changed")
        # Ignore host-dependent font metrics, compare actual diagram pixels.
        for x in range(3):
            for y in range((img.height - 160) // 430):
                a, b = 40 + x * 590, 160 + y * 430
                rect = (a + 16, b + 62, a + 546, b + 394)
                require(
                    img.crop(rect).tobytes() == current.crop(rect).tobytes(),
                    f"stale diagram: row {y} column {x}",
                )
    return "whitebox diagram pixels; detailed plates reported separately"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true", help="skip NumPy-based model checks")
    parser.add_argument(
        "--graphics", action="store_true", help="also verify atlas; requires Pillow"
    )
    parser.add_argument(
        "--runtime",
        action="store_true",
        help="exercise embedded behavior scripts with a Node server double",
    )
    args = parser.parse_args()
    base = [sys.executable, "-I", "-S", "-B", str(ROOT / "scripts/build.py")]
    standalone = subprocess.check_output([*base, "check"], text=True).strip()
    if args.runtime:
        subprocess.run(
            [sys.executable, "-B", str(ROOT / "scripts/test_build.py"), "--runtime"],
            check=True,
            stdout=sys.stderr,
        )
    suite = unittest.defaultTestLoader.discover(
        str(ROOT / "scripts"), pattern="test_kit.py" if args.core else "test_*.py"
    )
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful() or result.skipped or not result.testsRun:
        return 1
    data = exercise()
    if args.core:
        data["detailed_archive"] = "skipped"
    else:
        import details

        data["detailed_archive"] = details.verify(args.graphics)
    data.update(
        portable=standalone,
        runtime="server double; no game" if args.runtime else "not exercised",
        local_links=package_check(),
        tests=result.testsRun,
        npz="skipped" if args.core else "synthetic fixtures and archived local models",
        graphics=check_graphics() if args.graphics else "not checked",
        world="not accessed",
        agent_tasks="manual; not scored here",
    )
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, TypeError, KeyError, ImportError, OSError) as exc:
        print(f"failed: {exc}", file=sys.stderr)
        sys.exit(1)
