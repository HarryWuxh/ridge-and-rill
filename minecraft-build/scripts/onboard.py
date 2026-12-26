"""Local agent setup. Only identify with explicit permission can contact one game."""

import argparse
import hashlib
import ipaddress
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bundle


def verified_source():
    index = bundle.ROOT / bundle.INDEX
    if index.is_symlink():
        raise ValueError("Unexpected link in source")
    data = index.read_bytes()
    files = bundle.sums()
    if json.loads(data) != files:
        raise ValueError("Source checksum mismatch; fetch a clean copy")
    return {**files, bundle.INDEX: hashlib.sha256(data).hexdigest()}


def matches(folder, files):
    # Never execute a previously installed copy to decide whether it is safe to reuse.
    if folder.is_symlink() or not folder.is_dir():
        return False
    found = set()
    for path in folder.rglob("*"):
        if path.is_symlink():
            return False
        if path.is_dir() or (path.name == ".DS_Store" and path.is_file()):
            continue
        key = path.relative_to(folder).as_posix()
        if key not in files or not path.is_file():
            return False
        if hashlib.sha256(path.read_bytes()).hexdigest() != files[key]:
            return False
        found.add(key)
    return found == files.keys()


def install(parent, files):
    parent = Path(os.path.abspath(parent.expanduser()))
    # macOS exposes its own temporary directories through /var and /tmp.
    if sys.platform == "darwin" and parent.parts[1:2] in (("var",), ("tmp",)):
        parent = Path("/private") / parent.relative_to("/")
    if any(p.is_symlink() for p in (parent, *parent.parents)):
        raise ValueError("Choose a real skills directory, not a symlink")
    dest = parent / "minecraft-build"
    if dest.is_symlink() or dest.exists():
        if matches(dest, files):
            return dest, "reused"
        raise ValueError("Existing skill differs; left untouched. Review before upgrading")
    if bundle.ROOT in dest.parents:
        raise ValueError("Choose a directory outside the skill")
    parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=parent, prefix=".ridge-") as tmp:
        stage = Path(tmp) / "minecraft-build"
        for name in files:
            target = stage / name
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(bundle.ROOT / name, target)
        if not matches(stage, files):
            raise ValueError("Staged files changed")
        if dest.is_symlink() or dest.exists():
            raise ValueError("Destination appeared during install; stopped")
        stage.rename(dest)
    return dest, "installed"


def endpoint(value):
    host, sep, port = value.partition(":")
    try:
        address = ipaddress.IPv4Address(host)
    except ValueError:
        address = None
    private = ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16")
    if not (
        address
        and str(address) == host
        and any(address in ipaddress.ip_network(net) for net in private)
        and sep
        and re.fullmatch(r"[1-9][0-9]{0,4}", port)
        and int(port) <= 65535
    ):
        raise argparse.ArgumentTypeError("Specify one confirmed private IPv4:port")
    return value


def prepare_client(tmp, report):
    # Vendored dependencies only. Ignore local Go settings that could trigger downloads.
    go = shutil.which("go")
    if not go or not os.path.isabs(go):
        report["lan"] = "go_missing"
        return None
    env = dict(
        os.environ,
        GOWORK="off",
        GOPROXY="off",
        GOENV="off",
        GOFLAGS="",
        GOTOOLCHAIN="local",
        GOSUMDB="off",
        GOPATH=str(tmp / "modules"),
    )
    required = re.search(r"^go (\d+)\.(\d+)", (bundle.LAN / "go.mod").read_text(), re.MULTILINE)
    report["go_required"] = ".".join(required.groups())
    try:
        version = subprocess.check_output(
            [go, "version"], cwd=tmp, env=env, timeout=10, stderr=subprocess.PIPE, text=True
        )
        detected = re.search(r"\bgo(\d+)\.(\d+)", version)
        if not detected or tuple(map(int, detected.groups())) < tuple(map(int, required.groups())):
            report["lan"] = "go_incompatible"
            return None
        report["go"] = ".".join(detected.groups())
        source = tmp / "client"
        bundle.unpack(source)
        binary = tmp / ("builder.exe" if os.name == "nt" else "builder")
        subprocess.run(
            [go, "build", "-mod=vendor", "-o", str(binary), "."],
            cwd=source,
            env=env,
            check=True,
            capture_output=True,
            timeout=240,
        )
    except (OSError, subprocess.SubprocessError):
        report["lan"] = "build_failed"
        return None
    report["lan"] = "compiled"
    return binary


def identify(binary, server):
    result = subprocess.run(
        [str(binary), "-mode", "identify", "-server", server],
        cwd=binary.parent,
        timeout=45,
        capture_output=True,
        text=True,
        check=True,
    )
    # Preserve Go's quoted world name as data. Never relay raw connection logs.
    line = result.stdout.partition("\n")[0]
    if not re.fullmatch(r'world=".*" fingerprint=[0-9a-f]{64} permission=\d+', line):
        raise ValueError("No valid world identity returned")
    return line


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("install", allow_abbrev=False).add_argument(
        "--skills-dir", type=Path, required=True
    )
    sub.add_parser("doctor", allow_abbrev=False)
    join = sub.add_parser("identify", allow_abbrev=False)
    join.add_argument("--server", type=endpoint, required=True)
    join.add_argument("--allow-join", action="store_true", required=True)
    args = parser.parse_args(argv)
    if sys.version_info < (3, 9):  # noqa: UP036 - also invoked on unconfigured hosts
        raise ValueError("Python 3.9+ required")
    files = verified_source()
    subprocess.run(
        [sys.executable, "-I", "-S", "-B", str(bundle.ROOT / "scripts/build.py"), "check"],
        capture_output=True,
        timeout=90,
        check=True,
    )
    root, status = bundle.ROOT, "verified"
    if args.action == "install":
        root, status = install(args.skills_dir, files)
    report = {
        "skill": status,
        "entry": str(root / "SKILL.md"),
        "python": sys.version.split()[0],
        "offline": "ready",
        "world": "not_contacted",
    }
    with tempfile.TemporaryDirectory() as tmp:
        binary = prepare_client(Path(tmp), report)
        if args.action == "identify" and binary:
            try:
                report["identity"] = identify(binary, args.server)
                report["world"] = "identified_and_disconnected"
            except (ValueError, OSError, subprocess.SubprocessError):
                report["world"] = "identity_not_verified"
    print(json.dumps(report))
    return int(args.action == "identify" and "identity" not in report)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit("Setup stopped: " + str(exc))
