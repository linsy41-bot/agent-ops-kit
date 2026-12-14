# Agent Ops Kit

[简体中文](README.zh-CN.md)

Send a task in chat. Approve the plan on a card. One agent does the work and another vendor checks it. Accept the result or send it back on the same ticket. Sending it to someone else takes separate approval.

| Package | What you can try | Five-minute demo |
|---|---|---|
| [Super Agent](super-agent/README.md) | Approve work, inspect the evidence and request a second round in your terminal | `python3 super-agent/demo.py` |
| [Panel](panel/README.md) | Get three independent deduction ledgers and catch a reviewer who skipped the ending | `python3 panel/demo.py` |
| [Personal Data Hub](hub/README.md) | Share redacted Markdown and hand work across machines through an append-only mailbox | `python3 hub/demo.py` |

Run from the repository root with Python 3.9+ and Git. All demos use temporary directories, fixtures and local processes. They work offline without credentials.

## Who this is for

- People using multiple agents who want a second vendor to check the work, or who pass work between machines
- A single chat window may be simpler for occasional questions. Teams looking for a hosted scheduler will need separate infrastructure

## What works today

| Package | Exercised offline | Limits |
|---|---|---|
| Super Agent | Console cards, mock agents, work orders, acceptance and decision records | Feishu / Lark adapter tested with simulated requests only. Live bots and model CLIs unverified. Outbound delivery unimplemented |
| Panel | Parallel commands, receipt checks, sample deductions and summary scaffold | Supply real reviewers. The convener verifies and fills the final fix list manually |
| Hub | Two local Git repos, collector, worklog, letters and delivery probe | Configure remote Git sync yourself. Scheduled collection unimplemented |

Each package stands alone. See [setup](PACKAGING.md) for the skills and plugin.

## Credits

Super Agent draws on [DeepSeek's public super-agent design and prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) and the [Agent Autoloop kernel](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md).

## License

[MIT](LICENSE).
