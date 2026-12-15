[Agent Ops Kit](../README.md) · [简体中文](README.zh-CN.md) · [Installation](../PACKAGING.md) · [Skill](SKILL.md)

## Super Agent

**A decision card before dispatch. A result card after verification.** Run one ticket in the terminal or connect the reference Feishu / Lark adapter. A second provider checks the work against the questions agreed at the start.

```sh
python3 super-agent/demo.py
```

The offline run approves a book club announcement, returns it for a missing time and accepts the second draft. The two automated checks cover the request and round number. Add a time check to your own criteria if the invitation depends on it.

## Controls

Run `python3 super-agent/run.py` and enter a task. Use the Chinese labels shown in the terminal.

| Card | Input | Effect |
|---|---|---|
| 要你定 · Plan | 批准 / 取消 | Create the first order or cancel before dispatch |
| 结果卡 · Result | 打回 | Enter a revision note. It goes into a new order on the same ticket. |
| Result, checks passed | 可以 | Accept the local result |
| Result, any failed check | 取消 | Close without accepting. Rework is still available. |

[Verify the card digests](../EXAMPLES.md#one-ticket-two-orders) · [Card and order templates](templates.md)

## One ticket

```mermaid
sequenceDiagram
    actor User
    participant Runner
    participant Worker
    participant Checker
    User->>Runner: Request in chat or console
    Note over Runner: Lead and second planner propose in parallel
    Runner->>User: Both plans and criteria
    User->>Runner: Approve
    loop Each round on this ticket
        Runner->>Worker: Order with feedback
        Worker-->>Runner: Draft
        Runner->>Checker: Task, draft and criteria
        Checker-->>Runner: Verdict and evidence for each criterion
        Runner->>User: Result card
        User->>Runner: Accept, return with feedback or cancel if a check failed
    end
```

## External delivery

The runner stops at acceptance. The diagram shows a separate procedure for any downstream sender.

```mermaid
flowchart LR
    A[Accepted draft] --> B[Preview sender, recipient, content and permissions]
    B --> C{Authorized?}
    C -->|No| D[Hold]
    C -->|Yes| E[Send within scope and verify receipt]
```

## Operating rules

1. Return decisions to the channel where the task began. Confirm delivery before relying on a card.
2. Settle scope before work starts. An approval covers only the action shown.
3. Separate the two planners by provider. Separate the worker and checker the same way. The runner validates vendor labels, so verify who actually runs each command.

## Connect your commands

Copy [example.json](example.json) outside the repository. Replace the argument arrays with trusted commands. Use absolute paths because the working directory changes. Run `python3 super-agent/run.py --config config.json` with the actual config path. The process sends one JSON value on standard input and reads the reply from standard output.

| Role | Receives | Returns |
|---|---|---|
| `lead`, `second` | Role and original task | One proposal each |
| `worker` | Both plans, order, criteria and feedback | Draft text |
| `checker` | Task, result and criteria | An ordered JSON array with `question`, Boolean `pass` and nonempty `evidence` |

See [the sample commands](fake.py). Use `--output` with an existing private directory. The default is a new temporary directory. Each ticket has one `order-N.json` per round, a `ledger.jsonl` event log and an `authorizations.jsonl` decision log.

## Feishu / Lark

Use a custom app with bot capability and direct-message read, send and card update permissions. Set LARK_APP_ID, LARK_APP_SECRET, LARK_VERIFICATION_TOKEN and the intended user's LARK_OPEN_ID through the process environment. For global Lark set LARK_REGION to global. Route HTTPS POST requests to loopback port 8765 (override with LARK_PORT). While the foreground command `python3 super-agent/run.py --adapter lark` is running, use that HTTPS endpoint for event and card callbacks. Select unencrypted JSON v2 callbacks with verification token over TLS, subscribe to im.message.receive_v1 and card.action.trigger. Encrypted payloads are unsupported.

Send one text DM, tap the decision button, then accept or send back. After sending back, DM the revision note. One process handles one ticket and exits. The adapter checks the sender, message, card and event IDs, with process-local deduplication. Restart recovery and reliable background delivery are unimplemented. The reference tests simulate HTTP API results and callbacks. No live app has been tested.

[Send messages](https://open.feishu.cn/document/server-docs/im-v1/message/create) · [Update cards](https://open.feishu.cn/document/server-docs/im-v1/message-card/patch) · [Card callbacks](https://open.feishu.cn/document/feishu-cards/card-callback-communication/card-interaction-scene)

## Delivery failures

An overfilled card once returned success without reaching the phone. Bulk-closing old cards also triggered new notifications. Keep choices short, update in place and verify delivery separately. The original workflow ran for about a month on one platform with some manual handoffs. The public runner has no scheduled reminders or automatic outbound sender.

[Operating notes and card rules](PROTOCOL.md) · [Offline tests](test_flow.py)
