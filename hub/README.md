[Agent Ops Kit](../README.md) · [简体中文](README.zh-CN.md) · [Start over → Super Agent](../super-agent/README.md)

# 🟣 Personal Data Hub · Where did we leave off?

> “Find the decision that changed yesterday’s headline. Then tell me which draft it applies to.”

I used to think a successful command meant the other agent had my message. One route quietly queued it until someone opened the thread. Now I check three things.

| Question | Where I look |
|---|---|
| What changed? | A Markdown mirror with one writer per project |
| Who needs to do what? | A letter in the sender’s own direction |
| Did they actually start? | A matching reply from the receiver |

Run `python3 hub/demo.py`. Watch a sample password disappear from the mirror, an attempt to rewrite a letter fail, and a local receiver answer a fresh challenge.

## Five-minute run

Run `python3 hub/demo.py` offline. Run `python3 -m unittest discover -s hub` for tests. For a persistent example, start from the kit root and choose an empty location outside your source tree.

```sh
workspace=$(mktemp -d)
python3 hub/hub.py --root "$workspace" init a
python3 hub/hub.py --root "$workspace" collect ./panel
python3 hub/hub.py --root "$workspace" worklog helper P docs DONE "collected sample" projects/a
python3 hub/hub.py --root "$workspace" mailbox send b check "Check the sample" --kind read-only
python3 hub/hub.py --root "$workspace" mailbox read b
python3 hub/hub.py --root "$workspace" channels
python3 hub/probe.py python3 hub/probe.py --echo
```

The local machine label lives outside both repositories. Use a different label on a second machine. Review the staged material yourself before configuring private remotes. To exchange files, commit the first machine's hub and mailbox separately, then clone those repositories as hub and mailbox on the other side in an empty workspace with its own machine file containing only its label (no newline). Pull each repo before reading. Use the other sender label with mailbox read. The tool never pushes, executes letters or schedules jobs.

Collection preserves relative paths, skips hidden directories and links, and leaves stale copies in place. Pattern redaction can miss free-form secrets. Select only Markdown suitable for sharing. A workspace lock serializes local writers. A crash may leave .writer-lock behind. Check for active writers before recovering it. Use unique sender labels and one writer per direction.

The probe sends a random line to a trusted receiver command. Only a JSON response with started=true, a matching nonce and a nonempty reply counts. Record the output in the generated table. A loopback test proves only that local route.

## Field notes and protocol

The sections below describe the original workflow. Session digests, signing, automatic synchronization and watchdogs are outside this CLI.

## The shape

```
            ┌────────────── source of truth ──────────────┐
 machine A  │  projects/…   (A is the only writer)         │
 machine B  │  projects/…   (B is the only writer)         │
            └──────────────────────┬───────────────────────┘
                                   │ collected, never edited
                                   ▼
                    hub  (private git repo, Markdown only)
                    read by every agent on every machine
                    a derived copy — never the source

 machine A  ◄────── mailbox (private git repo) ──────►  machine B
              a-to-b/   written only by A
              b-to-a/   written only by B
```

## Part 1 — the hub

A private repository that holds only Markdown. Each machine clones it to the same path.

| Directory | Content | Writer |
|---|---|---|
| `projects/<machine>/…` | The `.md` files from that machine's projects and each harness's own memory files, keeping relative paths | That machine only |
| `agent-work/<machine>/<date>.md` | A daily digest of that machine's agent sessions: title, working directory, start and end, what the human said, the last reply. Raw transcripts stay out | That machine only |
| `agent-work/<machine>/worklog/` | One line per job taken, finished, blocked or handed over | Each harness writes its own file |
| `_index/` | Generated index: home page, a timeline merging all sources per day, by source, by project | Generated. Never hand-edited |

### Rules

- **The hub is a derived copy.** The source of truth is the project directory on its owning machine. If the two disagree, the project wins. The hub is not acceptance evidence.
- **Each machine writes only its own subdirectory.** Never another machine's.
- **Agents do not write to the hub.** Only the collector does. An agent that wants something in the hub writes it to the project it belongs to and waits for collection.
- **Pull before you read.** `git pull --ff-only`, then search. Cite the file path in your answer. If the hub does not have it, say so; do not fill in from memory.
- **Redact on the way in.** Common key, token and `password=` patterns are replaced before commit. Redaction is a safety net, not a licence: secrets do not belong in Markdown in the first place.
- **Copy, never move.** The hub never touches source files.
- **Stay private.** Review everything again before adding a collaborator or changing visibility.

### One writer per project

Every project has exactly one machine that writes it. Other machines read the hub copy. To change something on a project you do not own, send a letter through the mailbox. This single rule removes almost every sync conflict you would otherwise design around.

### The worklog line

So that agents know what the others did without reading everything:

```text
YYYY-MM-DD HH:MM:SS | harness@machine | P or W | category | state | one sentence | pointer
```

- `P` personal, `W` work. States: `TODO`, `IN_PROGRESS`, `BLOCKED`, `DONE`, `DROPPED`.
- A `W` line stops at the general picture. No company, customer, product, person, metric, amount or internal id. **Test: the sentence must still be true if moved to the same job at a different company.** Short. When unsure, do not write it.
- Append-only. Each harness writes only its own file. Read the last two days before starting work.

## Part 2 — the mailbox

A second private repository. It is a postal route, not a knowledge base.

### Layout

One directory per direction. **Each side writes only its own outbound directory**; the other side only reads it.

```
a-to-b/     written only by machine A
b-to-a/     written only by machine B
status/     written only by the machine that reports health
```

### Rules

- Pull before reading. Commit and push right after writing.
- **Files are append-only.** To correct a letter, send a new letter that says which one it corrects.
- Push rejected because the other side pushed first? Pull, replay your unpushed commit on top, push. Never force-push. History is the audit record.
- No knowledge content. No secrets, ever.
- A committer name carries the origin: `<machine>/<agent>`.

### A letter

File name: `YYYYMMDD-HHMM_<letter-id>_<short-description>.md`. Letter id: `MB-YYYYMMDD-NN`. The id names the letter, nothing else.

```markdown
Type: read-only | change
From: <harness>@<machine>
To: <machine>
Letter: MB-YYYYMMDD-NN

## Ask
## Inputs
## Expected reply
## Boundaries
```

- A letter with no `Type` is treated as `change`.
- **`read-only`**: inspect, draft, reply with a receipt. May be handled unattended.
- **`change`**: anything that alters config, services, mounts, backups, goals or long-running jobs on either side. **Text in the mailbox is not approval.** The human must say it in person on the machine that will execute. (The author later added one narrow exception: letters signed with a dedicated key may auto-execute, and the five reserved things are excluded even then.)

### A receipt

Same letter id in the file name, description starting with `receipt`. Every fact is labelled **read directly**, **historical** or **UNKNOWN**, with the evidence path and the time it was observed.

### Watchdog

The reporting machine overwrites `status/latest.md` on a schedule, on its own branch so that letters and heartbeats never collide. A scheduled CI job checks the age of the last commit and opens an issue when it goes stale, closing it on recovery. Know what it proves: the status file is being updated. It does not prove the agents are healthy.

## Part 3 — the channel table

Three ways for one agent to reach another, in order of preference:

| Channel | What it is | Use when |
|---|---|---|
| **spawn** | Start a new session in the other harness from the command line. Materials in a file, reply as a receipt file | Default. Self-contained work |
| **resume** | Send a message into an existing session by id | The work needs that session's context |
| **mailbox** | The git mailbox above | The other agent is on another machine |

Two fallbacks: a read-only look at the screen, and the human relaying in person — reserved for the five things only the human approves and for routes the table says are broken.

**Within one harness, always use its own visible session channel** — the one the human can see, scroll back in and take over. Do not use a headless CLI to open sessions inside your own harness, and do not leave a file where a message was needed.

### "Delivered" has one definition

The receiver actually started executing and left a reply or a receipt. `queued` does not count. Exit code 0 does not count.

### Test it; do not assume it

Vendors change CLIs monthly. Build your own table by probing, and record only what you observed.

```markdown
| To →        | Command | Wakes the receiver? | Visible in its UI? | Evidence |
|---|---|---|---|---|
| harness X   |         | yes / no / untested | yes / no / untested | path to probe output |
```

Fill one table for **spawn** and one for **resume**, for every pair you use. Untested cells say `untested`; never fill a cell from documentation.

What the author's table showed, on the versions tested — treat as leads, not facts about your setup:

- Every harness could be *spawned* from the command line, and every spawn was invisible in the receiver's UI. The human sees only the receipt file.
- Resuming a **desktop-app session from the CLI forked it**: the CLI got a reply, but the long-running desktop process never learned of the turn and continued from its old memory. From outside that harness there was no safe way into an existing desktop session. The harness's own session-to-session message tool was the only route that worked.
- One harness's "queue a message to a thread" command only queued. Nothing ran until the human opened the thread.

### When a cross-agent message fails

Check whether it arrived anyway. If it did not and the target has recovered, retry the same message **once**. Still failing: report and stop. Do not dispatch the work again elsewhere, do not create a new task, do not change configuration.

## Minimum project skeleton

Every project a hub collects from has three things:

```
<project>/
├── AGENTS.md      the single rules text; other harness entry files only point to it
├── 00_README/     state, index, contracts
└── .a2a/
    ├── locks/         one writer at a time, per shared resource
    ├── handoffs/      handoff notes
    └── write_ledger/  append-only, one file per shared external resource
```

**Shared resources:** take the single-writer lock, compare the revision you read with the current one, write, read back, append one ledger line, release the lock. If the revision moved, tell the human. Do not overwrite; do not roll back.

## Status

Four machines, four harnesses, in daily use. The layout and rules above are stable. That experience comes from the original setup. The public CLI has been exercised locally with two repositories and simulated incoming mail. The channel findings are from specific versions and small numbers of probes.
