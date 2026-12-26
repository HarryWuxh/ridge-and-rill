import argparse
import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import onboard


class OnboardingTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.base = Path(work.name).resolve()
        self.skills = self.base / "project with spaces" / ".agents" / "skills"
        self.dest = self.skills / "minecraft-build"

    def test_install_reuse_and_local_edit(self):
        expected = onboard.verified_source()
        dest, state = onboard.install(self.skills, expected)
        self.assertEqual((dest, state), (self.dest, "installed"))
        self.assertEqual(onboard.install(self.skills, expected)[1], "reused")
        (dest / "SKILL.md").write_text("my changes")
        with self.assertRaisesRegex(ValueError, "untouched"):
            onboard.install(self.skills, expected)
        self.assertEqual((dest / "SKILL.md").read_text(), "my changes")

    def test_symlink(self):
        self.skills.mkdir(parents=True)
        outside = self.base / "elsewhere"
        self.dest.symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            onboard.install(self.skills, {})
        self.assertFalse(outside.exists())

    def test_corrupt_source_or_interrupted_stage(self):
        with (
            patch.object(onboard.bundle, "sums", return_value={}),
            self.assertRaisesRegex(ValueError, "checksum"),
        ):
            onboard.verified_source()
        with self.assertRaises(OSError):
            onboard.install(self.skills, {"missing": ""})
        self.assertEqual(list(self.skills.iterdir()), [])

    def test_doctor_does_not_join_or_need_go(self):
        out = io.StringIO()
        with (
            patch("onboard.shutil.which", return_value=None),
            patch("onboard.identify") as join,
            redirect_stdout(out),
        ):
            self.assertEqual(onboard.main(["doctor"]), 0)
        join.assert_not_called()
        report = json.loads(out.getvalue())
        self.assertEqual(
            (report["offline"], report["lan"], report["world"]),
            ("ready", "go_missing", "not_contacted"),
        )

    def test_old_compiler_and_failed_build(self):
        report = {}
        with (
            patch("onboard.shutil.which", return_value=str(self.base / "go")),
            patch("onboard.subprocess.check_output", return_value="go version go1.24.1") as version,
        ):
            self.assertIsNone(onboard.prepare_client(self.base, report))
            self.assertEqual(report["lan"], "go_incompatible")
            version.return_value = "go version go1.25.1"
            with (
                patch.object(onboard.bundle, "unpack"),
                patch(
                    "onboard.subprocess.run", side_effect=subprocess.CalledProcessError(1, "go")
                ) as run,
            ):
                self.assertIsNone(onboard.prepare_client(self.base, report))
                self.assertEqual(report["lan"], "build_failed")
                self.assertEqual(run.call_args.kwargs["env"]["GOPROXY"], "off")

    def test_only_one_confirmed_endpoint(self):
        for host in ["192.168.0.2:1", "10.1.0.1:65535", "172.31.255.1:19132"]:
            self.assertEqual(onboard.endpoint(host), host)
        for host in [
            "localhost:19132",
            "127.0.0.1:80",
            "10.0.0.1",
            "192.168.0.1:0",
            "172.32.0.1:80",
            "8.8.8.8:80",
            "10.0.0.1:65536",
            "10.0.0.1/24:1",
            "10.0.0.1:80 -mode apply",
            "169.254.0.1:80",
        ]:
            with self.assertRaises(argparse.ArgumentTypeError):
                onboard.endpoint(host)

    def test_no_implicit_authorization(self):
        target = ["--server", "192.168.0.2:19132"]
        with (
            patch("onboard.prepare_client") as prepare,
            patch("onboard.identify") as join,
            redirect_stderr(io.StringIO()),
        ):
            for args in [
                ["identify", *target],
                ["identify", *target, "--allow"],
                ["identify", "--allow-join"],
                ["doctor", *target, "--allow-join"],
                ["apply", *target, "--allow-join"],
            ]:
                with self.assertRaises(SystemExit):
                    onboard.main(args)
            prepare.assert_not_called()
            join.assert_not_called()

    def test_identity_is_data_and_failure_is_not_a_connection(self):
        binary = self.base / "builder"
        server = "192.168.0.2:19132"
        line = 'world="Test world" fingerprint=' + "a" * 64 + " permission=1"
        with patch("onboard.subprocess.run") as run:
            run.return_value.stdout = line + "\nExtra text"
            self.assertEqual(onboard.identify(binary, server), line)
            self.assertEqual(
                run.call_args.args[0], [str(binary), "-mode", "identify", "-server", server]
            )
            run.return_value.stdout = "session ended"
            with self.assertRaises(ValueError):
                onboard.identify(binary, server)
        out = io.StringIO()
        with (
            patch("onboard.prepare_client", return_value=binary),
            patch("onboard.identify", side_effect=subprocess.TimeoutExpired("identify", 45)),
            redirect_stdout(out),
        ):
            self.assertEqual(onboard.main(["identify", "--server", server, "--allow-join"]), 1)
        self.assertEqual(json.loads(out.getvalue())["world"], "identity_not_verified")


if __name__ == "__main__":
    unittest.main()
