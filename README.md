**English** · [简体中文](README.zh-CN.md)　/　[Quick start](#quick-start) · [Connect your agent](PACKAGING.md) · [MIT](LICENSE)

![Linsy’s Agent Ops Kit · Dispatch, review, pick up tomorrow](assets/cover.svg)

I’m **Linsy**. I write about what happens when you put AI tools to work. This is my first open-source kit.

I had one agent writing, another checking sources, and a third tearing the draft apart. Sounded like a team. Then I noticed **the busiest person on the team was me, copying and pasting between windows.**

I turned three of those chores into skills. Pick the one you’re tired of doing.

| The chore | The skill | Try it from the repo root |
|---|---|---|
| Relaying instructions between agents and chasing updates | 🟢 [Super Agent · Dispatch](super-agent/README.md) | `python3 super-agent/demo.py` |
| Asking an AI that gave me 9/10 where the last point went | 🟠 [Panel · Review](panel/README.md) | `python3 panel/demo.py` |
| Retelling yesterday’s decisions every time I switch machines | 🟣 [Personal Data Hub · Handoff](hub/README.md) | `python3 hub/demo.py` |

## Quick start

You need Python 3.9+ and Git. All three demos run offline with local fixtures, no API keys and no third-party Python packages.

```sh
git clone https://github.com/linsy41-bot/agent-ops-kit.git
cd agent-ops-kit
python3 super-agent/demo.py
```

Watch what happens after **打回** (send back). The second draft adds Saturday at 3 pm to a book club invitation. Same ticket, one specific correction. To make the decisions yourself, run `python3 super-agent/run.py`. The console buttons are in Chinese. [Button guide](super-agent/README.md#console-controls)

---

## How I’d put together one AI field test

Suppose tomorrow’s story is *Which of three AI meeting assistants catches the most action items?* Here’s how I’d use the skills. These are prompts for a configured agent. Each package also works on its own.

### 🟢 01　Super Agent · Bring me the decision

> Compare three sets of meeting notes against the same transcript. Give me the owner, deadline and exact quote for every action item. Leave unstated dates blank.

The card I want before work starts asks one question. Does “let’s look at that next week” count as a commitment? Get that wrong and I’ll have three beautifully formatted tables measuring the wrong thing.

Two providers draft plans independently. I approve the scope on a card. One agent does the work, another provider checks it against the agreed questions, and the result comes back with evidence. I can accept it or send it back. **Accepting a result and sending it to someone else take separate decisions.**

[Follow the two diagrams →](super-agent/README.md) · [Read the skill](super-agent/SKILL.md)

### 🟠 02　Panel · Show me the deductions

> Give three independent reviewers the same frozen draft. For every half point lost, name the sentence, the standard and the fix. Keep their responses separate.

Say I’ve written “A was the most accurate.” Here’s the kind of feedback I can actually use.

| Claim | What the evidence misses | Next edit |
|---|---|---|
| A was the most accurate | I counted real tasks recovered, but never counted invented ones | Add false positives or narrow the headline to “Which tool missed the fewest tasks?” |

That’s an example. In the demo I deliberately cut off the last section for reviewer C. Watch it get flagged for a rerun. **A confident score from someone who missed the ending has no place in the summary.**

[Catch the incomplete review →](panel/README.md) · [Compare the two rubrics](panel/rubrics.md)

### 🟣 03　Personal Data Hub · Pick up tomorrow

> Last night I changed “most accurate” to “fewest missed tasks.” Find the decision and the draft it belongs to before pitching three headlines.

Give a fresh agent yesterday’s working title and it may cheerfully put back the very claim I cut.

I keep decisions in a searchable Markdown mirror. Requests for the next person or agent travel through a separate mailbox. Each project has one writer. A correction becomes a new letter, so the next reader can see why the headline changed.

[Walk through the handoff →](hub/README.md) · [Inspect the delivery probe](hub/probe.py)

---

## What you can reproduce today

| Package | Tested locally | What you’ll need to connect |
|---|---|---|
| Super Agent | Terminal approval, two plans, cross-provider role checks, rework and decision logs with mock agents | The [Feishu / Lark adapter](super-agent/lark.py) has simulated tests only. Live bots and model CLIs are unverified. Automatic outbound delivery is unimplemented |
| Panel | Three concurrent commands, deduction checks, truncated review detection and a summary scaffold | Configure reviewer commands and dedicated homes. The convener verifies and fills in the final fix list |
| Hub | Two local Git repos, Markdown redaction, letters, worklog and a receipt probe | Configure Git remotes for sync. Scheduled collection is unimplemented |

If you mostly ask quick questions in one chat, this kit adds overhead. If you’re already the person relaying messages between agents, start with Super Agent.

## Install one or try all three

- **Pick a skill.** Give your agent the entire directory, or load the three together as a local Claude Code plugin. [Setup guide](PACKAGING.md)
- **Read the field notes.** My favorite failure was a command that exited successfully while the card never reached my phone. [What happened](super-agent/README.md#things-that-went-wrong-so-you-can-skip-them)
- **Still copying and pasting?** [Tell me where you get stuck](https://github.com/linsy41-bot/agent-ops-kit/issues). A made-up example is perfect

## Credits

Super Agent draws on [DeepSeek’s public design and prototype](https://github.com/deepseek-ai/dsh-superagent-prototype) and the [Agent Autoloop kernel](https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md). The way I’ve introduced this collection owes a nod to [Khazix Skills](https://github.com/KKKKhazix/khazix-skills).

**Linsy** · [Agent Ops Kit](https://github.com/linsy41-bot/agent-ops-kit) · [MIT](LICENSE)
