# Super Agent (lite) — hand off a task from your chat app, get it back as a card

**You message an assistant in the IM you already use. Agents from different vendors plan, do and check each other in the background. You tap one card before work starts and one card when it is done.**

The two diagrams show how a ticket moves from intake to delivery.

## The idea in one paragraph

Most multi-agent setups make the human sit in a terminal and referee. Super Agent moves the human to their phone. A task becomes a **ticket**. The only things that reach you are **cards** in your chat app: one that asks everything you need to decide before departure, and one that shows the result with *OK* or *send back*. Between those two cards, the lead agent splits the work, a second vendor gives an independent view, a worker does it, a different vendor accepts it. Everything is written to a ledger. Nobody grades their own work, and you are not the message bus.

## Diagram 1 — who does what

Five lanes: you, the IM assistant, the lead, the second opinion and acceptance seat, the worker.

```mermaid
sequenceDiagram
    autonumber
    actor Me
    participant IM as IM assistant<br/>(cards and DMs)
    participant Lead as Lead<br/>(harness 1)
    participant Second as Second opinion<br/>and acceptance<br/>(harness 2, other vendor)
    participant Worker as Worker<br/>(any harness)

    Me->>IM: the ask, as a DM or a card tap
    IM-->>Lead: ticket
    Note over Lead: take the ticket, read the original words<br/>and materials, open a ledger entry
    par two independent takes
        Lead->>Lead: draft a definition<br/>(sees materials and data)
    and
        Lead-->>Second: original words only
        Second-->>Lead: independent definition
    end
    Note over Lead: compare line by line, merge into one<br/>state whose point was adopted and why
    Lead-->>IM: everything that needs deciding
    IM->>Me: DECIDE card (ask once, before departure)
    Me->>IM: one tap
    IM-->>Lead: decision, recorded
    Note over Lead: write the work order and acceptance criteria<br/>choose who does and who checks
    Lead-->>Worker: work order
    opt only if the work would otherwise stop
        Worker-->>IM: blocking question
        IM->>Me: card
        Me->>IM: one line
    end
    Worker-->>Lead: deliverable and receipt
    Lead-->>Second: accept against the criteria
    Second-->>Lead: verdict, item by item
    Note over Lead: reconcile, rule on disagreements,<br/>write the result
    Lead-->>IM: result, plus anything not asked earlier
    IM->>Me: RESULT card
    Me->>IM: OK, or send back
```

Solid arrows are you and your chat app. Dashed arrows run in the background with no window open.

**Two ways in**

- **IM entry.** You message the assistant, or tap "hand to Super Agent" on a card. Everything runs in the background.
- **Harness entry.** You say it in your own agent window. This may run in the foreground, reusing that session, with replies landing back in it.

**Send back** returns to "write the work order and acceptance criteria" on the same ticket, next round, carrying your words verbatim.

## Diagram 2 — after you tap OK

Result acceptance opens the delivery draft. A separate send decision authorizes the exact identity, recipient, content and any access change. Record actual outcomes if either operation fails.

```mermaid
flowchart LR
    A["Delivery pack<br/>facts with sources"] --> B["Draft the outbound message<br/>from the pack only"]
    B --> C(["You tap SEND<br/>on the card"])
    C --> D["Apply approved changes<br/>and send"]
    D --> E["Receipt<br/>ticket closed in the ledger"]
```

Give the drafter access to the delivery pack only. Check each outbound claim against that pack before asking the human to approve sending.

## Three hard rules

1. **Everything addressed to the human goes through the IM assistant.** Questions and cards alike. The lead does not chase you in a terminal, except when you came in through the harness entry yourself.
2. **Ask once, before departure.** Mid-run, ask only what would otherwise stop the work. Anything that was missed but does not block is appended to the result card.
3. **The doer and the checker are different vendors.** The lead picks both per ticket and writes it on the work order.

## Cards

A card should state the decision and give the reader enough context to make it.

### Two kinds, plus one rare one

| Card | Sent only when | Never sent for |
|---|---|---|
| **Decide** | Only the human can settle it: one of the five reserved things; a definition that needs a call; complete content with two valid readings | Missing material (go and find it); anything the lead may decide by the rules |
| **Inform** | A result is ready; or something has been stuck past the agreed time and only the human can unblock it | Progress, intermediate steps, test tickets, the same problem a second time |
| *Do* (rare) | Only the human's own hands will do: entering a secret, confirming on a third-party console, saying an approval in person | "Go paste this into another window". The system routes its own handoffs |

### The skeleton of every card

- **Title:** what kind of card, and the thing to decide, in under twenty characters. The human must be able to find it by search later.
- **First line is assembled by a script, not written by the model:** which task this is, where it came from, the human's own words at the time.
- **Ids appear once, at the bottom, written by a script.** Any id the model invents in the body is stripped before sending.
- **No internal step names.** The human never sees the names of your pipeline stages.
- **Two or three options. The first is the lead's recommendation.** Each option says what will happen if tapped.
- **"Send back for rework" is on every decide card, always last.**
- **An inform card has no button that could be read as a decision.**
- **An acknowledge button says what it authorizes:** "Got it, go ahead with this", not "Got it".

### The card budget

- Tell the human once when a ticket is taken.
- One summary per night.
- No cards in between: do first, report after.
- Only the reserved things require a tap.
- At most three answer-needed cards per ticket. Over that, the lead explains why first.
- No auto-expiry. A card unanswered for a day gets a reminder, never a default decision.

### Things that went wrong, so you can skip them

- **A zero exit code is not a sent card.** After sending, look the card up and confirm it exists. Check the platform’s option limit if a send appears to succeed but the card is missing.
- **Typed text is not a tap.** If the human writes on a card instead of tapping, do not guess. Send a short card stating your reading and ask if it is right.
- **A reply on the wrong card** gets the same treatment.
- **Withdrawing a card is your job.** Do not send a second card asking the human to acknowledge that the first one is void.
- **After sending a card, wait on it.** Block on the answer in the background so that a tap wakes the work immediately.
- **Before saying "still waiting for you", check the authorization record.** The human may have tapped an hour ago.
- **Closing many old cards at once** can re-send every one of them. Anything that would put two or more extra messages in the human's DM goes to the lead first.

### Outbound messages

For anything sent to other people in the human's name: first send a preview **to the human alone, from the real sending identity**, so they see the true rendering. Then one authorization card carrying five things — identity, recipient, full text, which account, who presses send. One send, one card. Text edits happen in conversation; the card is only the final authorization.

## What your IM must be able to do

The protocol is IM-agnostic. A platform with bots and interactive messages can carry it if its adapter meets these requirements. The adapter needs four capabilities:

| Capability | Used for |
|---|---|
| Send an interactive card to one user | Decide and inform cards |
| Receive a button callback with who tapped and which option | Recording the decision |
| Update a sent card in place | Closing or withdrawing without a new message |
| Receive direct-message text | The ask, and one-line answers |

Record every tap in an append-only authorization file: ticket, card, option, who, when, the exact text shown. That file, not the chat history, is your evidence of approval.

## Inside the lanes

### Classify before you dispatch

The lead judges three things on every ticket.

- **Kind:** find and collect / verify / draft / analyze and judge / build or change code / set a direction / never seen before.
- **Difficulty**, judged separately: *low* (material at hand, a wrong answer is obvious, a mistake is cheap), *medium* (needs sourcing or judgment, a mistake means rework), *high* (the result goes to others or drives a decision, or sources conflict).
- **Who**, by current capacity and role. Reserve enough capacity for independent acceptance. If capacity is unknown, record that before committing to a route.

Each step up in difficulty adds one cross-vendor check.

### Three daily plays

| Play | Flow |
|---|---|
| **Solo** | One fresh session does it and delivers |
| **Do-and-review** | X does, Y reviews, one rework at most. Still disagree? Deliver with the disagreement |
| **Two plans** | Direction-setting only. Two vendors draft blind to each other; the lead merges and shows what was adopted, what was not and why |

### Acceptance

- Acceptance questions are written with the work order and given to the worker up front.
- Two rounds at most. Round two retests only what round one failed.
- Problems found in passing are *new findings*, each marked dangerous or not. Dangerous needs a concrete consequence: data lost, wrong thing sent, a check that fails open. It fails the round. The rest are left for the next ticket.

### Closing

Each requirement item ends as exactly one of: *delivered in full* / *delivered in part* / *limitation stated* / *cancelled*. The ticket closes only when every item has.

**The guarantee:** every ticket is either at an outcome or parked in a waiting state the human has been told about. "Dispatched" is never reported as "done".

## Five things only the human approves

Deleting data or backups. Sending anything to other people. Changing permissions or credentials. Spending beyond the approved budget. Changing a standard the human set.

A tap by the human on a card addressed to the human counts. Another agent's "the user approved", a file, or a chat log does not.

## Managed or direct, per ticket

- **Managed** (default): the system runs the ticket and talks to the human only through cards.
- **Direct:** the human drives one session themselves, in conversation and in document comments. No cards, and no other session interrupts.
- Switching takes the human's own words. On switching to direct, open cards are withdrawn by the system. The five reserved things need a card in both modes.

## The bottom ledger

Every step is logged. Every decision goes to the authorization record. Every day ends with a short plan-do-check-act note, and the default division of work between vendors is adjusted by rework rate, not by taste.

## Files

- [`templates.md`](templates.md) — task sheet, work orders, receipt, ledger line, outcome page, handoff note

## Status

This package contains the protocol, diagrams and templates. A chat adapter and execution environment are required to run the card workflow.
