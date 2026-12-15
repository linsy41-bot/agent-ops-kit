[Agent Ops Kit](../README.md) · [简体中文](README.zh-CN.md) · [Installation](../PACKAGING.md) · [Skill](SKILL.md)

## Panel

**Independent document review with a deduction ledger.** Give three reviewers the same frozen document. A score of 8.5 requires 1.5 points in deductions, each tied to a passage, a standard and a proposed fix.

```sh
python3 panel/demo.py
```

The demo runs local fixtures. Reviewer C discards the last section before answering. Look for these status lines, with temporary paths omitted.

```text
未隔离用户规则
A OK
B OK
C 重跑 (last heading mismatch)
```

The first line warns that dedicated user homes are missing. The demo exits successfully when it catches C. The normal runner exits with status 2 if any review needs another pass. It does not retry automatically. A matching heading cannot establish that someone read the entire document.

## What the runner checks

```mermaid
flowchart LR
    V[Version + brief + rubric] --> A[Reviewer A]
    V --> B[Reviewer B]
    V --> C[Reviewer C]
    A --> X{Valid receipt?}
    B --> X
    C --> X
    X -->|Yes| S[Summary template]
    X -->|No| R[Flag for rerun]
```

- The document hash identifies the reviewed bytes. Each command starts in a different directory outside Git. The runner checks for modified inputs and holds responses until all three commands exit.
- A receipt has fields `0` through `6` in order. The final heading must match. Each dimension's deductions must add up to 10 minus the score.
- Two gates are reported separately. Can the numbers be reproduced? Can the reader make a decision? The runner checks the labels. The convener checks the evidence.

## Review a document

1. Finish the draft. Use Markdown headings beginning with `#`. Fill in the [brief](brief.md), omitting the author’s self-assessment and previous scores.
2. Choose the shared scale and one [rubric](rubrics.md). Supply screenshots or a PDF separately for layout review. The runner handles text only.
3. Configure three trusted reviewer commands with different vendor labels and separate homes. [Command format and example](RUN.md)
4. From the kit root, substitute your actual paths and run the command below.

```sh
python3 panel/review.py document.md filled-brief.md rubric.md config.json
```

Open the printed `summary.md` and the adjacent JSON replies. The runner produces empty tables. Verify quotations, merge fixes by agreement, retain dissent, then enter scores and gate results. Keep the convener's judgment separate.

## Two ways a review can lose independence

A shared folder once made an earlier reply available to later reviewers. Separate folders fixed that path, but user-level instructions still influenced the responses. Use dedicated homes and check what each command loads. Processes under one operating system account can still access other readable files.

The original method was tried over roughly seven rounds across two document types. This distribution uses simulated reviewers in its tests. The [protocol](PROTOCOL.md) covers stopping rules, differences between reviewers and limits on comparing scores.

[Sample response](fake.py) · [Validation code](review.py) · [Offline tests](test_review.py)
