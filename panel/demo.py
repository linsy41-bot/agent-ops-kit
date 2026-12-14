from pathlib import Path
import sys
import tempfile
from review import run, HERE


def demo():
    with tempfile.TemporaryDirectory() as tmp:
        doc = Path(tmp) / "sample.md"
        doc.write_text("# Design\nUse a local queue.\n## Evidence\nTests passed.\n")
        reviewers = [{"vendor": name, "command": [sys.executable, str(HERE / "fake.py")] +
                      (["--truncate"] if name == "C" else [])} for name in "ABC"]
        return run(doc, HERE / "brief.md", HERE / "rubrics.md", reviewers)


if __name__ == "__main__":
    if demo()[0] != ["OK", "OK", "重跑 (last heading mismatch)"]:
        raise SystemExit("unexpected review result")
