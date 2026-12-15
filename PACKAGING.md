[Agent Ops Kit](README.md) · [简体中文](PACKAGING.zh-CN.md) · [Examples](EXAMPLES.md)

## Installation

| Goal | Requirement | Check |
|---|---|---|
| Try a workflow | Git and Python 3.9+ | Run an [offline example](README.md#quick-start) from the kit root |
| Add a skill to a project | Copy one package directory | Find the skill and scripts in a new session |
| Load all three in Claude Code | Keep the repository and manifest together | Check for all three entries in the skills list |
| Give an agent a subset of the rules | Merge the relevant AGENTS.md sections | Resolve links against your local copy |

> A skill describes the workflow. Scripts run it. Loading a skill grants no authority to configure services, modify files or send messages.

## Codex project skill

From the kit root, set the first line to an existing project. Choose `super-agent`, `panel` or `hub`. The last command stops before copying if the skill directory already exists.

```sh
project="$HOME/example-project"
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

## Live inputs

- [Super Agent](super-agent/README.md) needs four command entries and your acceptance criteria, plus a bot if you want chat cards
- [Panel](panel/README.md) needs a frozen document, filled brief, rubric and three reviewer commands
- [Hub](hub/README.md) needs an empty workspace and a shareable Markdown folder. Add private remotes for sync

The demos ran in a clean clone. Verify plugin loading, model access and live callbacks in your own setup. Keep private tickets, receipts and credentials outside the public repository.

## Troubleshooting

- **Script missing.** Run the installation steps from the kit root. If you copied one skill, switch to its folder and run `python3 demo.py`.
- **Vendor conflict.** Check the providers behind the commands. The two planners need different vendors, as do the worker and checker.
- **Hub rejects collection.** Initialize an empty workspace. Keep the source and workspace out of each other's directory trees.
