[Agent Ops Kit](../README.md) · [简体中文](README.zh-CN.md) · [Next → Hub](../hub/README.md)

# 🟠 Panel · Where did the last point go?

> “Show me one line I should change, the standard it falls short of and how to tell when I’ve fixed it.”

I ask three reviewers to work from the same frozen text. Each keeps a ledger. I start with the fixes they agree on and keep the dissenting notes beside them.

Run `python3 panel/demo.py`. A and B return balanced deductions. C missed the final heading. The line **重跑 (last heading mismatch)** is the test catching it. The demo exits successfully when that check works. A real round exits 2 when a reviewer needs another pass.

[Run a real round](RUN.md) · [Prepare the brief](brief.md) · [Choose a rubric](rubrics.md)

The notes below cover the manual review method. The runner separates working directories and holds replies until every command exits. Commands under the same OS account can still access other readable files.

## When to use it

- A finished or nearly finished document that carries your name: a business review, a data analysis, a strategy memo, a slide deck, a long research piece, a design or architecture doc.
- You intend to revise. If you have already decided not to change it, do not spend the quota.

## When not to use it

- Drafts. "Not written yet" hides every real problem.
- One-paragraph notices. Ask one model, or read it yourself.

## How one review runs

1. **Freeze the version.** Record a revision id or the first 12 hex digits of the file's sha256. Export full text. If the export drops formatting or images, say so at the top in a clearly marked note.
2. **Pick a rubric** by document type from [`rubrics.md`](rubrics.md) and copy it whole into the brief. No rubric for this type? Draft one and let the panel critique the rubric in the first round.
3. **Fill the brief** from [`brief.md`](brief.md). Give only what the reader of the document would know. Never: the author's self-assessment, the previous round's scores, a change log.
4. **Build three separate working directories**, each holding exactly the brief, the rubric and the document. Outside any git repository.
5. **Send to all three at once.**
6. **Completeness check.** Each reply must begin by quoting the title of the document's last section. Wrong title means that reviewer did not get the full text: rerun it.
7. **Balance check.** In every dimension, deductions must sum to 10 minus the score, and every line needs evidence and a concrete fix. A ledger that does not balance goes back.
8. **Recompute the reviewers' arithmetic.** Reviewers like to write "if you remove X the gap becomes Y". Check it against the source before it enters the summary.
9. **Summarize: fix list first, scores second.** Format below.
10. **Revise, then run again with fresh sessions.** Reviewers never see the previous round.

## The deduction ledger

One table per dimension. This is the body of every reply.

| Field | What goes in it |
|---|---|
| Deduction | One sentence: what is short |
| Points | In steps of 0.5. The column must sum to 10 minus the score |
| Evidence | The quoted sentence, or its location |
| Standard | Which recognized standard requires otherwise, by name |
| Fix | Where to change, what to change it to (give a model sentence for wording fixes), how to verify. One fix per line. "Strengthen", "clarify", "add detail" are rejected |
| Points back | How much this dimension recovers if the fix lands |
| Fix type | wording / missing fact / needs a decision / needs a system change |

Below each table, two lines: **what it takes to reach 9**, and **what still separates 9 from 10**.

The point values are false precision. Models are noisy. Use the values only to rank the fix list; never compare them across rounds.

## Two hard gates, outside the score

Scored separately as pass / fail so they cannot be averaged away by good prose.

1. **Can the numbers be recomputed?** Parts sum to totals, or the reconciling item is shown. One number has one version. Units agree.
2. **Can the reader decide something after reading?** Each rubric has its own variant. A status broadcast with no ask fails.

Two or more reviewers failing a gate means *fail*. One means *in doubt*, with the reason attached.

## Independence — the only thing that makes this worth doing

Break any of these and the round is a second opinion, not a panel result.

1. **Reviewers do not see the author's process.** No chat history, no drafts, no "what I think works".
2. **Reviewers do not see each other.** Separate directories. Replies are written somewhere the others cannot read.
3. **The convener does not score.** Their own view goes in a separate section and never counts toward consensus.
4. **The convener is not the session that helped write the document.** That session has a stake.
5. **Same-vendor reviewer?** If you wrote with vendor A and one reviewer is also vendor A, that reviewer must be a fresh, context-free instance, and the summary must say so.

### Your global rules file is leaking into your reviewers

Found the hard way: CLI reviewers load your user-level rules (`AGENTS.md`, `GEMINI.md` and the like) even when you pass the flags that sound like they would prevent it. The reviewers came back using the author's own reporting habits — which means the author's writing preferences were sitting in the reviewers' context.

| Attempt | Rules still in context? | Verdict |
|---|---|---|
| "Ignore rules / ignore user config" flags | Yes | Does nothing for the global rules file |
| An "isolation statement" at the top of the prompt | Yes, but the visible symptoms stop | Mitigation only |
| **A dedicated review home** (point the CLI's home / config directory at an empty one, and log in there yourself once) | No | **Fix** |

Keep that home empty of rules files. Probe before every real round: ask the reviewer to list any user rules it can see; the answer should be "none". Observed on specific CLI versions with a small number of probes — verify on yours.

## The summary

```markdown
## Panel summary · RP-YYYYMMDD-NN
- Type / rubric / frozen version / models and tiers used / material sent (text, text+PDF, text+screenshots)
- Independence self-check: sealed dirs? no author notes? same-vendor reviewer disclosed?

### 1. Fix list (three ledgers merged and de-duplicated)
| # | Fix | Dimension | Raised by | Consensus | Points back (median) | Fix type | Who can supply it | Convener check |

Sort by consensus (3/3, 2/3, 1/3), then by points back.
3/3 must be fixed. 2/3 probably. 1/3 listed separately; the author decides.

### 2. Scores      per dimension: three scores, the median, the spread. Spread >= 2: list each reviewer's grounds. Do not reconcile.
### 3. Hard gates
### 4. Hard errors outside the ledgers
### 5. What was done right (raised by two or more)
### 6. The three habits most worth changing
### 7. Convener's own view (does not count toward consensus)
### 8. Next: stop condition reached? another round?
```

The convener merges and verifies. The convener does not mediate: where reviewers disagree, the disagreement is reported as is.

## When to stop

- **Target reached:** every dimension's median is 9 or above and both gates pass.
- **Plateau:** two rounds in a row with every median moving 0.5 or less, and the top of the fix list is all *missing fact / needs a decision / needs a system change*. Stop reviewing. Hand the list to whoever can supply the facts. More rounds now only measure noise.

## Reading scores over time

- Compare scores only within one rubric. Across rubrics, compare only the two gates.
- Use the **median** of the three, not the mean.
- A difference under 1 point is noise. Look at a rolling median of three reviews.
- A model upgrade, a changed brief or a changed rubric is a **break** in the timeline. Do not compare across it.
- The strong signal is not the score. It is a **habit tag** — "headline number unverified", "totals do not tie", "no decision requested", "correlation written as cause" — that stops appearing three reviews in a row.

## Reviewing layout

Layout cannot be judged from plain text. Send a PDF or full-width screenshots, plus plain text for quoting. With text only, reviewers write comments on form and give no score.

## Cost

About five minutes of wall time per round on three subscription plans in the author's setup. Before sending anything that is not yours alone to share, check each vendor's data-use setting and your own obligations.

## Files

- [`brief.md`](brief.md) — the reviewer brief, ready to copy
- [`rubrics.md`](rubrics.md) — shared scale, the two gates, two rubrics, and how to write a new one

## Status

Method version 0.2, marked *under validation*. Used for about seven rounds across two document types (business reviews; system and architecture documents). The other rubric types are untested. The reference runner prepares the summary. A convener verifies and merges the three ledgers.
