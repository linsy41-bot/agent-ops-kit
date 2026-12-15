[Home](README.md) · [简体中文](PACKAGING.zh-CN.md)

# Install one skill or load the kit

A **skill** teaches an agent the workflow. The **plugin** bundles all three skills. Python runs the demos and the actual workflow steps. Try a [demo](README.md#quick-start) before installing anything.

## Ask your agent

Paste this into a coding assistant with local file access. Swap the directory name for `panel` or `hub` if you like.

> Inspect the skill and scripts at https://github.com/linsy41-bot/agent-ops-kit/tree/main/super-agent. Install the whole super-agent directory as a project skill. Stop if the destination exists. Run only the offline demo and tell me what changed when the ticket came back.

## Codex project skill

From the kit root, set the first line to your target Git project. The command creates a new directory and stops if the name is taken.

```sh
project="/path/to/your/project"
skill=super-agent
dest="$project/.agents/skills"
test -d "$project" && mkdir -p "$dest" && mkdir "$dest/$skill" && cp -R "$skill/." "$dest/$skill/"
```

Start a new session in that project and type `$super-agent`. Keep the scripts and templates with SKILL.md. [Codex skills](https://learn.chatgpt.com/docs/build-skills)

## Claude Code local plugin

From the kit root, validate the manifest and load this folder for the session. Look for super-agent, panel and hub in the skills list.

```sh
claude plugin validate .
claude --plugin-dir .
```

[Loading a local plugin](https://code.claude.com/docs/en/plugins/overview) · [Manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference)

## Tools that read AGENTS.md

Merge the relevant [fragment](AGENTS.fragment.md) into your existing instructions. Point its links to your copy of the kit. [AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## Bring your own task

- [Super Agent](super-agent/README.md) needs four command entries, plus a bot if you want chat cards
- [Panel](panel/README.md) needs a frozen document, filled brief, rubric and three reviewer commands
- [Hub](hub/README.md) needs an empty workspace and a shareable Markdown folder. Add private remotes for sync

The demos ran in a clean clone. Verify plugin loading, model access and live callbacks in your own setup. Keep private tickets, receipts and credentials outside the public repository.
