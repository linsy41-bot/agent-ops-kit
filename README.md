## Super Agent (lite)

[简体中文](README.zh-CN.md)

Give one agent a task and another vendor the acceptance criteria. You decide what to authorize up front, then review the evidence on a result card.

This first release contains a [skill](super-agent/SKILL.md), [two workflow diagrams](super-agent/README.md) and [templates](super-agent/templates.md). You can walk through a ticket in text. Live cards require your own chat adapter and agent runtime.

## Try one ticket

1. Ask for a one-page comparison of two public libraries. On the decision card, agree on the libraries, audience and comparison criteria
2. Give the worker a concrete test. Each claim about compatibility must link to a versioned source
3. Have an independent reviewer check the frozen comparison against that test. Record missing evidence beside the affected claim
4. Review the result card. Accept the comparison or send it back on the same ticket. Sending it to anyone else requires a separate decision

See [setup instructions](PACKAGING.md) for Codex, Claude Code and tools that read AGENTS.md.

Super Agent draws on [DeepSeek's public super-agent design and prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) and the [Agent Autoloop kernel](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md).

## License

MIT.
