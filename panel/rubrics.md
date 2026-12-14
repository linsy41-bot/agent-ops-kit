# Panel — rubrics

Pick one rubric by document type and copy it whole into the reviewer's directory as `rubric.md`.

Scores are comparable **only within one rubric**. Changing a rubric's dimensions or anchors is a break in your score timeline.

## Shared by every rubric

**Scale, per dimension, half points allowed**

| Score | Meaning |
|---|---|
| 10 | A recognized model of the form. No reviewer can find a deduction that could be recovered |
| 9 | First-rate. Only flaws that do not affect use |
| 7 | Complete and usable. Needs local fixes |
| 5 | Acceptable. The reader can use it but must supply reasoning or checks themselves |
| 3 or below | Structural defect. The reader cannot use it, or will be misled |

**Gate 1 — the numbers can be recomputed.** Parts sum to totals, or the reconciling item is shown. One number has one version throughout. Units agree. Known data problems state their blast radius.

**Gate 2 — the reader can decide something.** Each rubric states its own variant.

**Form** is scored only when a PDF or screenshots were sent.

---

## Rubric A — business review / monthly report

| Dimension | What to look at | 5 | 7 | 9 |
|-|-|-|-|-|
| Data analysis | Definitions, baseline, comparable periods; variance analysis; attribution that sums back to the total change | Numbers can be checked, but there are unexplained differences or an unargued baseline | Minor definition or baseline flaws that do not change the conclusion | Definitions, baseline and comparable periods all stated; sensitivity tested; attribution closes |
| Strategic reasoning | So-what, options, trade-offs | Sharp observations that stop at the phenomenon | Insight holds and options exist; some judgments thinly evidenced | Every key fact is carried to "what it means, how big, which options, which one I recommend", with the cost stated |
| Business planning | Profit bridge, driver tree, rolling forecast and scenarios, delivery against the last commitment | Variance analysis without a bridge or driver breakdown | Bridge and drivers present; forecast or follow-through missing | Bridge, drivers, scenarios and follow-through all present; next-period actions map to driver items |

**Gate 2 variant:** what can the reader decide, and are there options, a recommendation, the cost, an owner and a deadline (the decision-memo standard)?

---

## Rubric B — system, architecture and design documents

Reference points: design docs at large engineering organizations, architecture decision records, the READMEs and agent instruction files of leading open-source projects.

| Dimension | What to look at | What 9 looks like |
|-|-|-|
| Position and reader | Within one screen: what this is, for whom, how to use it; where a human and an agent each start reading | Within the first ten lines the reader knows what this document answers, what it does not, and where to find the rest |
| Structure and layering | Stable content separated from volatile content; levels neither overlap nor leave gaps | The stable part needs no edits for months; the volatile part lives in one place, dated |
| Consistency and single source | Each fact defined once; numbers recomputable | No number in two versions; every status carries a check date and a source |
| Claims and evidence | Claims no stronger than evidence; status levels clear; bad data reported as bad | Every "it works" states the object, scope and date; the opening claims are directly supported by the body |
| Agent executability | Entry point, write permissions, forbidden zones, hand-back, who to ask on failure | A freshly started agent can begin correctly from this document plus one or two links |
| Roadmap | Milestones, measures, order, conditions to cut or freeze | The reader can decide what to fund, what to cut and what comes first, and knows how success will be judged |

**Gate 2 variant:** the reader can decide what to invest in, what to cut and what to do first.

---

## No rubric for your document type?

1. Draft 4–6 dimensions with anchors at 5, 7 and 9. Name the recognized standard behind each dimension.
2. Attach the draft to the first round's brief and ask each reviewer, in at most five lines, which dimension is missing and which anchor is vague.
3. Revise once, add it to your library marked *under validation*, and mark a break in the timeline.

Types the author has drafted but not yet exercised: pure data analysis, strategy research, presentations, long-term research. They will be added here once each has survived a real round.
