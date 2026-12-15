[Agent Ops Kit](../README.md) · [简体中文](README.zh-CN.md) · [Installation](../PACKAGING.md) · [Skill](SKILL.md)

## Personal Data Hub

**Share context across machines without giving every agent write access to the original.** One Git repository holds Markdown copies. A second carries requests and replies. Each project has one designated writer.

```sh
python3 hub/demo.py
```

The demo uses a temporary local workspace. Check for `Source unchanged`, a masked value, `Existing letter refused` and `delivered`. The last line confirms a local loopback. It says nothing about another machine until you test that route.

## Two repositories

```mermaid
flowchart LR
    P[Owning project] -->|Collect| H[Markdown mirror]
    H -->|Read| B[Machine B]
    A[Machine A] -->|Request| M[Mailbox]
    M -->|Read| B
    B -->|Reply| A
```

Read from the mirror and edit the original project on its owning machine. Send corrections as new letters. A letter with no clear type is treated as a change request. Reading a letter only displays it.

## Build a local workspace

Run from the kit root. The sample collects the public Markdown files in the Panel directory. Keep the workspace separate from the source.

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

The message goes to `mailbox/a-to-b`. The read command looks for replies in `b-to-a`, so the initial result is empty. The final command tests the local probe independently of the mailbox.

The local machine label lives outside both repositories. Use a different label on a second machine. Review the staged material yourself before configuring private remotes. To exchange files, commit the first machine's hub and mailbox separately, then clone those repositories as hub and mailbox on the other side in an empty workspace with its own machine file containing its unique label. Pull each repo before reading. Use the other sender label with mailbox read. The tool never pushes, executes letters or schedules jobs.

Collection preserves relative paths, skips hidden directories and links, and leaves stale copies in place. Pattern redaction can miss free-form secrets. Select only Markdown suitable for sharing. A workspace lock serializes local writers. A crash may leave .writer-lock behind. Check for active writers before recovering it. Use unique sender labels and one writer per direction.

The probe sends a random line to a trusted receiver command. Only a JSON response with started=true, a matching nonce and a nonempty reply counts. Record the output in the generated table. A loopback test proves only that local route.

## Why a reply matters

One route accepted a message but left it queued until a window opened. Another forked a new conversation when asked to resume one. Verify the receiving context before relying on the route. Repeat the probe after changing versions.

The original workflow spanned four machines and four agent environments. This CLI tests two local clones. Scheduling, session digests, signing and automatic synchronization are outside its scope.

[Full protocol](PROTOCOL.md) · [Collection and mailbox commands](hub.py) · [Probe](probe.py) · [Offline tests](test_hub.py)
