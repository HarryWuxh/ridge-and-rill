"""Assemble an offline LAN source tree, check an unpacked skill or build a release."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LAN = ROOT / "lan"
VENDOR = LAN / "vendor.zip"
PATTERNS = (
    "LICENSE",
    "NOTICE.md",
    "SKILL.md",
    "START.md",
    "agents/openai.yaml",
    "evals/evals.json",
    "references/*.md",
    "assets/*.png",
    "assets/island-home.html",
    "assets/*.md",
    "assets/*.json",
    "assets/Builder.mcpack",
    "assets/parts/*.json",
    "assets/scenes/*.json",
    "assets/details/*.npz",
    "assets/details/catalog.json",
    "assets/details/index.html",
    "assets/details/views/images.json",
    "assets/details/views/*.webp",
    "scripts/*.py",
    "scripts/*.js",
    "scripts/*.mjs",
    "scripts/*.cc",
    "lan/go.mod",
    "lan/go.sum",
    "lan/*.go",
    "lan/vendor.zip",
)
INDEX = "SHA256SUMS.json"


def files():
    for pattern in PATTERNS:
        paths = sorted(ROOT.glob(pattern))
        if not paths:
            raise ValueError(f"missing: {pattern}")
        for p in paths:
            if not p.is_file() or p.is_symlink() or p.resolve() != p.absolute():
                raise ValueError(f"not an ordinary file: {p.name}")
            yield p.relative_to(ROOT).as_posix(), p


def sums():
    return {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in files()}


def emit(z, key, data):
    z.writestr(zipfile.ZipInfo(key), data, compress_type=zipfile.ZIP_DEFLATED)


def vendor(out):
    with tempfile.TemporaryDirectory() as td:
        folder = Path(td) / "vendor"
        subprocess.run(
            ["go", "mod", "vendor", "-o", str(folder)],
            cwd=LAN,
            check=True,
            env={**os.environ, "GOWORK": "off", "GOPROXY": "off", "GOTOOLCHAIN": "local"},
        )
        for line in (folder / "modules.txt").read_text(encoding="utf-8").splitlines():
            if line.startswith("# ") and not list((folder / line.split()[1]).glob("*LICEN*")):
                raise ValueError("missing license: " + line)
        with zipfile.ZipFile(out, "x") as z:
            for p in sorted(folder.rglob("*")):
                if p.is_symlink():
                    raise ValueError("unexpected link")
                if p.is_file():
                    emit(z, p.relative_to(folder).as_posix(), p.read_bytes())


def unpack(out):
    out.mkdir(parents=True, exist_ok=False)
    for name in ("go.mod", "go.sum", "main.go", "main_test.go"):
        shutil.copyfile(LAN / name, out / name)
    with zipfile.ZipFile(VENDOR) as z:
        if sum(f.file_size for f in z.infolist()) > 100_000_000:
            raise ValueError("unexpected vendor size")
        root = (out / "vendor").resolve()
        for f in z.infolist():
            dest = root / f.filename
            if "\\" in f.filename or ":" in f.filename or not dest.resolve().is_relative_to(root):
                raise ValueError("invalid dependency path")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as writer:
                writer.write(z.read(f))


def acceptance(archive, work):
    # Reopen the ZIP as a receiver. No source tree, Go module download, or operator session.
    with zipfile.ZipFile(archive) as z:
        z.extractall(work)
    scripts = work / "minecraft-build" / "scripts"
    run = [sys.executable, "-I", "-S", "-B"]
    for script, args in [
        ("bundle.py", ["verify"]),
        (
            "build.py",
            [
                "plan",
                "garrison",
                "--at",
                "15",
                "83",
                "-42",
                "--turn",
                "270",
                "--out",
                "example.json",
            ],
        ),
        (
            "build.py",
            ["pack", "--model", "minecraft-build/assets/sample.json", "--out", "custom.mcpack"],
        ),
        ("bundle.py", ["lan", "--out", "client"]),
    ]:
        subprocess.run([*run, str(scripts / script), *args], check=True, cwd=work)
    subprocess.run(
        [sys.executable, "-B", str(scripts / "harness.py"), "--graphics", "--runtime"],
        cwd=work,
        check=True,
    )
    env = {
        **os.environ,
        "GOWORK": "off",
        "GOENV": "off",
        "GOPROXY": "off",
        "GOTOOLCHAIN": "local",
        "GOPATH": str(work / "modules"),
        "GOMODCACHE": str(work / "no-downloads"),
        "MB_TEST_PLAN": str(work / "example.json"),
    }
    subprocess.run(
        ["go", "test", "-count=1", "-mod=vendor", "."], cwd=work / "client", env=env, check=True
    )
    subprocess.run(
        ["go", "build", "-mod=vendor", "-o", "builder", "."],
        cwd=work / "client",
        env=env,
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("vendor", "lan", "release"):
        sub.add_parser(name).add_argument("--out", type=Path, required=True)
    sub.add_parser("verify")
    args = parser.parse_args()
    if args.action == "lan":
        unpack(args.out)
        print("LAN source ready:", args.out)
    elif args.action == "vendor":
        vendor(args.out)
    elif args.action == "release":
        subprocess.run(
            [sys.executable, "-I", "-S", "-B", str(ROOT / "scripts/build.py"), "check"], check=True
        )
        index = sums()
        if args.out.exists():
            raise ValueError("choose a new destination")
        with tempfile.TemporaryDirectory() as td:
            artifact = Path(td) / "candidate.zip"
            with zipfile.ZipFile(artifact, "x") as z:
                for key, p in files():
                    emit(z, "minecraft-build/" + key, p.read_bytes())
                emit(z, "minecraft-build/" + INDEX, json.dumps(index, indent=2).encode())
            acceptance(artifact, Path(td) / "recipient test")
            with args.out.open("xb") as out:
                out.write(artifact.read_bytes())
        print(
            len(index), "files + index; SHA256:", hashlib.sha256(args.out.read_bytes()).hexdigest()
        )
    else:
        actual = sums()
        expected = json.loads((ROOT / INDEX).read_text(encoding="utf-8"))
        if actual != expected:
            raise ValueError("archive contents changed")
        print(len(actual), "payload checksums verified")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        sys.exit(f"failed: {exc}")
