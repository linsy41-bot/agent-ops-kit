from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from demo import demo, HERE
from hub import redact, safe, label, init


class Hub(unittest.TestCase):
    def test_demo(self):
        demo()

    def test_redact(self):
        for item in ["password=example", "API_KEY: example", 'token="example"',
                     "Authorization: Bearer example", "ghp_" + "example123", "app_secret=example"]:
            self.assertNotIn("example", redact(item))

    def test_paths(self):
        for bad in ("../peer", "a-to-b", "/outside", ".."):
            with self.assertRaises(ValueError):
                label(bad)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init(root, "a")
            for name in ("hub", "mailbox"):
                self.assertTrue((root / name / ".git").is_dir())
            (root / "link").symlink_to(root / "hub")
            with self.assertRaises(ValueError):
                safe(root, "link", "a")

    def test_two_machines(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            init(a, "a")
            b.mkdir()
            (b / "machine").write_text("b\n")

            def cli(root, *args):
                return subprocess.check_output([sys.executable, str(HERE / "hub.py"),
                                                "--root", str(root), *args], text=True)

            cli(a, "mailbox", "send", "b", "review", "Read the guide", "--kind", "read-only")
            for name in ("hub", "mailbox"):
                git = ["git", "-C", str(a / name)]
                subprocess.run(git + ["add", "."], check=True)
                subprocess.run(git + ["-c", "user.name=demo", "-c", "user.email=demo@example.org",
                                      "-c", "commit.gpgsign=false", "commit", "-qm", "sample"], check=True)
                subprocess.run(["git", "clone", "-q", "--no-local", str(a / name), str(b / name)], check=True)
            self.assertIn("[read-only", cli(b, "mailbox", "read", "a"))
            cli(b, "channels")
            for state in ("TODO", "DONE"):
                cli(b, "worklog", "helper", "P", "docs", state, "review", "guide")
            lines = (b / "hub/agent-work/b/worklog/helper.md").read_text().splitlines()
            self.assertEqual(len(lines), 2)
            self.assertTrue(all(len(line.split(" | ")) == 7 for line in lines))
            self.assertFalse((b / "hub/agent-work/a").exists())

    def test_queued(self):
        result = subprocess.run([sys.executable, str(HERE / "probe.py"), sys.executable,
                                 "-c", "print('queued')"], capture_output=True)
        self.assertEqual(result.returncode, 1)
