# Panel — reviewer brief

Copy the block below. Replace every `{{…}}`. All three reviewers get the **same text, character for character**.

Rules for filling it in:

- Give only the background the document's reader would already have.
- Never include: what the author thinks is good, what the last review said, what changed in this version. Each of the three destroys independence.

```markdown
# Review brief: quality assessment of a {{document type}}

## Who you are
A senior reviewer who knows what first-rate looks like for this kind of material: {{fields named by the rubric, e.g. FP&A / data analysis and causal inference / strategy consulting / business presentations / research methods / engineering design docs and ADRs}}.

## What you are reviewing
`document.md` in this directory{{, plus the PDF / screenshots}}.
- The document is: {{one sentence; state units for numbers}}
- The reader is: {{role}}. They will use it for: {{pre-read / live presentation / long-term reference / an agent reads it before starting work}}
- The author is: {{role}}
- Material you received: {{plain text only | text + PDF | text + screenshots}}. {{If text only: comment on form, give no form score.}}
Set aside the author's house style. Measure only against standards the market recognizes.

## Rubric
`rubric.md` in this directory ({{rubric name}}): {{N}} dimensions and two hard gates. Each dimension 1–10, half points allowed.
10 = a recognized model of the form, no deduction that could be recovered. 9 = first-rate. 7 = usable, needs local fixes. 5 = acceptable, but the reader must supply reasoning themselves.
{{First use of a new rubric: this rubric is a draft. In at most five lines at the end, say which dimension is missing and which anchor is vague.}}

## How to review
- Use mainstream, recognized standards. Name each one you apply.
- The author asked explicitly: no flattery, no reassurance. Say what is good only if it is true.
- Criticize the work, not the person. Every point needs evidence: a quoted sentence or a location.
- Mark your own calculations as calculations and show the arithmetic. Do not state them as findings.
- Do not rewrite the document. Do not dodge a judgment for lack of background: state your assumption and judge.
- Read only the files in this directory. Do not browse.

## What to return (Markdown, numbered as below)
0. **Header**: files read, images seen, limitations, and **the title of the document's last section** (this verifies you received the full text).
1. **Scores and gates**: one table, a score and a one-line reason per dimension. For each gate: pass or fail, with evidence.
   - Gate 1: the numbers can be recomputed (parts sum to totals, one version per number, consistent units)
   - Gate 2: {{the rubric's variant}}
2. **Deduction ledger per dimension** (the body of your reply). One table per dimension. Deductions must sum to 10 minus the score.

   | # | Deduction | Points | Evidence | What the standard requires | Fix (where, to what, how to verify) | Points back | Fix type |
   |-|-|-|-|-|-|-|-|

   - Points: steps of 0.5
   - Fix type: wording / missing fact / needs a decision / needs a system change
   - Fix: one change per line, specific enough to act on. Give a model sentence for wording fixes. "Strengthen", "clarify", "add detail" are not fixes
   - Under each table: **To reach 9:** which lines. **From 9 to 10:** what remains, or "nothing recoverable after 9"
3. **Hard errors**, at most 15, not already in the ledgers: one number in two versions, totals that do not tie, broken references, contradictions. Each: location and evidence, the problem, the consequence.
4. **Form**: structure, headings, tables and charts, density, readability. {{With PDF / screenshots: also a form score 1–10.}}
5. **The three habits most worth changing**: habits, not local repairs. One sentence each, plus one sentence on how it shows here.
6. **One-line verdict**: the single point where this is furthest from first-rate.

Work alone. Do not consult other opinions. At most {{word limit}} words.
```

## The one-line message that launches each reviewer

```text
Read brief.md, rubric.md and document.md in this directory and complete the review exactly as the brief asks. Read only these files. Do not browse. Your final answer is the full review in Markdown.
```

For a reviewer that cannot read files and needs the text inlined: measure the size first, confirm it fits the model's input limit, and rely on header item 0 to catch truncation.

## Accepting a reply

- Header item 0 matches the real last-section title. Otherwise rerun that reviewer.
- Items 0–6 present. Mark a missing item "missing"; do not fill it in for them.
- Every ledger balances, every line has evidence and an actionable fix. Otherwise send it back.
- Reviewer arithmetic recomputed against the source: *verified / wrong / cannot verify*.
- The reply does not echo your personal reporting conventions. If it does, your rules leaked into the reviewer — see the README.
