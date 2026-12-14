import unittest
import json
from demo import demo
from review import validate, last_heading


class Panel(unittest.TestCase):
    def test_blind(self):
        status, folders, path = demo()
        self.assertEqual(status, ["OK", "OK", "重跑 (last heading mismatch)"])
        self.assertEqual(len(set(folders)), 3)
        for folder in folders:
            self.assertFalse(any((p / ".git").exists() for p in folder.parents))
            self.assertEqual(sorted(p.name for p in folder.iterdir()), ["brief.md","document.md","rubric.md"])
        for key in ("未隔离用户规则", "Fix list", "Scores", "Gates"):
            self.assertIn(key, path.read_text())
        reply = json.loads((path.parent / "reply-1.json").read_text())
        reply["2"][0]["points"] = 2
        with self.assertRaisesRegex(ValueError, "unbalanced"):
            validate(reply, "Evidence")
        del reply["5"]
        with self.assertRaisesRegex(ValueError, "missing"):
            validate(reply, "Evidence")

    def test_fence(self):
        self.assertEqual(last_heading("# Real\n~~~\n# False\n~~~"), "Real")
