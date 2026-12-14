# Super Agent (lite) — templates

All files for one task live in one folder: `tasks/<task-id>/`.

## Task sheet (written by A at intake)

```markdown
## <task-id>

- Source: who asked, their exact words, where, when. Relayed? Write "relayed, original not checked".
- For whom / used where: the human's words. If inferred, mark "inferred".
- Kind / difficulty / play:
- Mode: managed (the system runs it and reports by card) | direct (the human drives one session themselves)

### Requirement items
| # | What is wanted | Delivered to | Who accepts |
|---|---|---|---|

Copy the requester. If an item is unclear, ask; do not interpret.
```

## Decide card

```text
<kind> | <the thing to decide>                        ← title, searchable

[Context]      (line 1 assembled by script) Which task, where it came from, your words at the time.
[Recommendation] What the lead proposes, in one or two lines.
[Options]      1. <recommended>  → what happens if you tap it
               2. <alternative>  → what happens if you tap it
               3. Send back for rework → returns to the work order, same ticket, next round
[If unanswered] Reminder after 24h. Nothing is decided for you.
<ticket id · card id>                                  ← written by script
```

## Result card

```text
Result | <task in a few words>

[What you asked]   Your original words.
[What you get]     Per requirement item: delivered in full / in part / limitation / cancelled. Where it is.
[Disagreements]    Where doer and checker disagreed, each side, the lead's ruling.
[Not asked earlier] Open questions that did not block the work.
[Options]          1. OK, go ahead → prepares an outbound draft for a separate send decision
                   2. Send back for rework → write what is wrong; it travels verbatim
<ticket id · card id>
```

## Authorization record (append-only)

```text
<timestamp> | <ticket> | <card id> | <option tapped> | <who> | <revision and sha256 of the retained card snapshot>
```

## Work order to C (worker)

```text
Dispatch <task-id>-C<n>

[Role]
You are C, the worker. Do this order. It was issued by A, the lead. Put questions in your receipt; do not contact the human.

[Goal]
One sentence: after this is done, what has become what.

[Context]
The human's original words, verbatim. Current state, what is already decided, why this is needed. Only what the work requires.

[Inputs]
Files to read, absolute paths, one line each on what it is.

[Deliverable]
What to hand in and where (absolute paths). You may write only to the locations listed here.

[Acceptance]
How A will verify, item by item, each one decidable true or false. Run them yourself before you hand in.

[Boundaries]
Always: none of the five reserved things; never read or print secrets; no files outside the list; no scheduled or long-running jobs.
Plus anything specific to this order.

[Report back]
Write your receipt to tasks/<task-id>/receipt_C<n>.md in the receipt format.
```

## Work order to B (second opinion)

Same shape, with these differences:

```text
[Role]      You are B. Work read-only. At intake, give an independent opinion. At acceptance, issue an itemized verdict against the frozen criteria. The lead reconciles the record.
[Goal]      Draft your own plan from the request, or check the frozen deliverable against its criteria. The order names the stage and inputs.
[Context]   The human's original words and necessary background only. NOT the other plan's author's reasoning, NOT the owner's leaning.
[Deliverable] One file with your independent plan or an itemized verdict. Give evidence and a suggested change for each objection.
```

## Receipt

```markdown
## Receipt <task-id>-C<n>

- Session / harness / model:
- Started / finished:

### Done
What was produced, where (paths), and what was read back to confirm it.

### Self-check against acceptance
| # | Acceptance item | Result | Evidence |
|---|---|---|---|

Write counts as x / y per group. Do not write "all green". An expected failure states its reason.

### Not done / not verified
### Questions for A
### Facts vs inference
Mark each non-obvious claim: read directly | historical | UNKNOWN.
```

## Ledger line

One line per state change, append-only.

```text
<timestamp> | <task-id> | <state> | <who> | <note / pointer>
```

States: `received`, `awaiting approval`, `queued`, `running`, `needs human`, `handed off`, `delivered`, `failed`.
The last two are outcomes. `handed off` is a waiting state the human has been told about, not an outcome.

## Outcome page (written at close)

```markdown
## Outcome <task-id>

| # | Requirement item | Result | Remaining / owner |
|---|---|---|---|
|   |                  | delivered in full / delivered in part / limitation stated / cancelled | |

- Disagreements delivered as-is:
- New findings left for the next ticket:
- Status label:
```

## Handoff note

Write one before finishing, blocking, being interrupted, running out of context, or switching harness or machine. A later note for the same order is a new file; never overwrite.

```markdown
## Handoff <order-id> · <harness>@<machine> · <time>

1. Confirmed definitions — each with the human's words and where they were said. Inferences listed separately.
2. Sources and versions — path + first 12 hex of sha256, or link + revision. As-of time.
3. Completed — what was done, what was read back.
4. Gaps — not done, not verified, awaiting confirmation.
5. Write locks — held, released?
6. Resume point — the next agent's first step, which file, which section.
7. Key decisions and why — also append to DECISIONS.md.
8. Next — who acts, who is being waited on, which gate it is stuck at.

Missing items say "none" or "unknown". Never leave one blank.
A next step written in a handoff note is not an authorization.
```

The receiver reads the latest handoff note, checks that source versions still match, and only then continues. If they do not match: report first.
