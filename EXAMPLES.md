[Agent Ops Kit](README.md) · [简体中文](EXAMPLES.zh-CN.md) · [Installation](PACKAGING.md)

## One ticket, two orders

The default worker echoes instructions. This example tests the decisions around a draft. From the repository root, run the complete block in a POSIX shell with UTF-8 enabled. It uses local fixtures and writes to a fresh temporary directory.

```sh
work=$(mktemp -d) && python3 super-agent/run.py --output "$work" <<'INPUT'
起草周末读书会通知
批准
打回
补上周六下午三点
可以
INPUT
python3 - "$work" <<'PYTHON'
from pathlib import Path
import hashlib, json, sys

ticket, = Path(sys.argv[1]).iterdir()
rows = [json.loads(line) for line in (ticket / "authorizations.jsonl").read_text().splitlines()]
assert [r["choice"] for r in rows] == ["批准", "打回", "可以"]
for r in rows:
    card = json.dumps(r["card"], ensure_ascii=False, sort_keys=True).encode()
    assert r["ticket"] == r["card"]["ticket"] == ticket.name
    assert hashlib.sha256(card).hexdigest() == r["sha256"]
order = json.loads((ticket / "order-2.json").read_text())
assert order["feedback"] == "补上周六下午三点"
print("1 ticket / 2 rounds / 3 verified card digests")
PYTHON
```

Expected output ends with `1 ticket / 2 rounds / 3 verified card digests`. Inspect the files under `$work`. The digest checks the card against the stored hash. Anyone able to replace both can also change the record. Restrict access to the directory.

## Release note

**Worked example · manual handoffs.** A change adds CSV export. How should a team handle a release note claiming that spreadsheet export is now available?

| Step | Input | Decision and record |
|---|---|---|
| [Super Agent](super-agent/README.md) | “Draft a release note. Name only formats covered by a passing test.” | Approve the scope. The worker proposes “Export to Excel.” The checker cites a CSV test. Return the draft and require the exact format. |
| [Panel](panel/README.md) | Freeze the revised Markdown and a rubric covering feature claims. | A reviewer deducts one point because the title still says “Excel.” Verify the cited line, then change it to “Export a table as CSV.” |
| [Hub](hub/README.md) | Save the final decision in the owning project. Collect only the shareable note. | Send a read-only request for the other machine to identify the format and revision. Match the reply to the request before marking the handoff complete. |

The operator transfers the selected text at each boundary. The kit has no shared scheduler, automatic publication or built-in release-note writer. Real prose requires configured agents. Never forward the raw approval log as project context.

## Design notes

- **Approval has a scope.** The most useful record after rework is the text that caused the revision. Keeping both orders lets the next person reconstruct the change. [Order template](super-agent/templates.md)
- **Scores need a trail.** With a score of 8.5, the deductions must total 1.5. A balanced ledger can still cite the wrong sentence. Check it against the frozen copy. [Receipt format](panel/brief.md)
- **Delivery has a witness.** A route once queued a message successfully but did no work until a window opened. A fresh challenge makes a stale reply easier to detect. [Receiver contract](hub/probe.py)

## Verification

Run tests from a clean checkout. They use local fixtures. No provider account is required.

```sh
python3 -m unittest discover -s super-agent
python3 -m unittest discover -s panel
python3 -m unittest discover -s hub
```

| Check | Passing behavior |
|---|---|
| [Super Agent](super-agent/test_flow.py) | Cancellation creates no order. A shared worker/checker vendor is rejected. Mock callbacks and card digests are checked. |
| [Panel](panel/test_review.py) | The truncated fixture triggers a rerun. Review directories stay outside Git. |
| [Hub](hub/test_hub.py) | A second local clone reads the letter. A queue acknowledgement alone fails the probe. |

For a deployment, test one live chat round, a reviewer run with separate homes or an actual remote receipt, depending on the skill you use. Keep live data and credentials out of the repository.
