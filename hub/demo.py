from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def demo():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "workspace"

        def cli(*args, reject=False):
            result = subprocess.run([sys.executable, str(HERE / "hub.py"), "--root", str(root), *args],
                                    capture_output=True, text=True)
            if reject:
                if not result.returncode or "immutable" not in result.stderr:
                    raise RuntimeError("expected refusal")
            else:
                result.check_returncode()
            return result.stdout

        cli("init", "a")
        source = Path(tmp) / "source"
        note = source / "notes" / "hello.md"
        note.parent.mkdir(parents=True)
        original = b"hello\npassword=" + b"example-only"
        note.write_bytes(original)
        cli("collect", str(source))
        mirror = (root / "hub/projects/a/notes/hello.md").read_text()
        assert note.read_bytes() == original and mirror == "hello\npassword=[REDACTED]"
        print("Source unchanged ·", mirror.splitlines()[-1])
        cli("worklog", "helper", "P", "docs", "DONE", "example", "notes/hello.md")
        letter = ["mailbox", "send", "b", "example", "Please check", "--letter", "MB-20000101-01"]
        cli(*letter)
        letter[4] = "rewrite"
        cli(*letter, reject=True)
        print("Existing letter refused")
        incoming = root / "mailbox/b-to-a"
        incoming.mkdir()
        (incoming / "20000101-0000_MB-20000101-02_reply.md").write_text("No type supplied")
        assert "[change · display only]" in cli("mailbox", "read", "b")
        print("Missing Type → change · display only")
        cli("channels")
        probe = str(HERE / "probe.py")
        subprocess.run([sys.executable, probe, sys.executable, probe, "--echo"], check=True)


if __name__ == "__main__":
    demo()
