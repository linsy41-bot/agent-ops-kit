import json
from pathlib import Path
import sys

text = Path("document.md").read_text()
if "--truncate" in sys.argv:
    text = text.split("## Evidence")[0]
title = [line.lstrip("# ") for line in text.splitlines() if line.startswith("#")][-1]
print(json.dumps({
    "0": title,
    "1": {"scores": {"Evidence": 9}, "gates": ["pass", "fail"]},
    "2": [{"dimension": "Evidence", "points": 1, "evidence": "Evidence section",
           "standard": "Reproducibility", "fix": "Attach the versioned test output",
           "type": "missing fact", "back": 1}],
    "3": [], "4": "Text only", "5": ["Cite the test"], "6": "Add the missing source"
}))
