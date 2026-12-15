[English](README.md) · [简体中文](README.zh-CN.md)　 /　 [Quick start](#quick-start) · [Installation](PACKAGING.md) · [Examples](EXAMPLES.md) · [MIT](LICENSE)

![Agent Ops Kit — approvals, reviews and handoffs for AI agents](assets/cover.svg)

**Agent Ops Kit** gives developers three independent skills for coordinating AI agents. Check what a person approved, which draft a reviewer saw and whether another machine actually picked up the work.

| Skill | What you can verify | Run from the repo root |
|---|---|---|
| [Super Agent](super-agent/README.md) | Approve dispatch on a card. Revisions stay on one ticket. Try the console or configure chat. | `python3 super-agent/demo.py` |
| [Panel](panel/README.md) | Three reviewers get the same draft. A mismatched final heading flags a review for rerun. | `python3 panel/demo.py` |
| [Personal Data Hub](hub/README.md) | Share redacted project notes. Delivery requires a matching reply. | `python3 hub/demo.py` |

## Quick start

Use Python 3.9+ and Git. The demos run offline with the standard library, local fixtures and no API keys. Start with one ticket.

```sh
git clone https://github.com/linsy41-bot/agent-ops-kit.git
cd agent-ops-kit
python3 super-agent/demo.py
```

![Console excerpts from the scripted two-round ticket. The operator approves the plan, returns the first draft and accepts the revision.](assets/ticket.gif)

**Both checks passed. The invitation still had no time.** The checker verified the task text and round number, exactly as configured. The operator returned the draft with “Saturday at 3 pm.” The second work order carries that instruction on the same ticket.

Run `python3 super-agent/run.py` to make the decisions yourself. The console uses Chinese labels. [Button guide](super-agent/README.md#controls) · [Inspect the saved decisions](EXAMPLES.md#one-ticket-two-orders)

---

## What counts as evidence?

Each skill records a different event. A workflow can use one, two or all three. The operator chooses what to pass between them.

![Three independent paths. Super Agent records approval, Panel prepares a summary and Hub keeps copies and letters in separate repositories.](assets/flows.svg)

- **Approval.** `authorizations.jsonl` contains the choice, the full card and its SHA-256 digest. Accepting a draft grants no permission to send it to others.
- **Review.** `summary.md` lists the version and receipt status above blank tables. Even when the deductions add up, the editor must verify each citation.
- **Handoff.** Separate repositories store copies and letters. A probe checks the receiver’s start signal, a fresh challenge and a reply. Completion still requires verification.

[Follow a release note through all three skills](EXAMPLES.md#release-note) · [Read the design notes](EXAMPLES.md#design-notes)

## Choose an entry point

- **Try a local workflow** with the commands above. Each directory stands alone. For a single question in one chat, the extra records are rarely worth maintaining.
- **Install a skill** by copying the whole directory. [Codex, Claude Code and AGENTS.md setup](PACKAGING.md)
- **Connect an agent** using the contracts in [Super Agent](super-agent/SKILL.md), [Panel](panel/SKILL.md) or [Hub](hub/SKILL.md). The included examples use simulated agents.

## Implementation status

| Package | Reproducible locally | Integration boundary |
|---|---|---|
| Super Agent | [Two proposals, approval, rework and checker validation](super-agent/test_flow.py) | [Feishu / Lark](super-agent/lark.py) has simulated callbacks only. Live bots and model commands are unverified. No automatic external delivery. |
| Panel | [Concurrent commands, receipt validation and a summary template](panel/test_review.py) | Supply reviewer commands and dedicated homes. The convener completes the tables. |
| Hub | [Two local Git repositories, redaction, worklog, mail](hub/test_hub.py) and a [loopback probe](hub/probe.py) | Configure private remotes for sync. No scheduler or automatic execution of letters. |

[Reproduce the checks](EXAMPLES.md#verification) · [Report an issue with a sanitized example](https://github.com/linsy41-bot/agent-ops-kit/issues)

---

## Project

Built by [Linsy](https://github.com/linsy41-bot) to study how people delegate work to multiple agents and verify the result. Released under the [MIT License](LICENSE).

Super Agent draws on the [DeepSeek prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) and [Agent Autoloop](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md). [Khazix Skills](https://github.com/KKKKhazix/khazix-skills) inspired the independent skill format.
