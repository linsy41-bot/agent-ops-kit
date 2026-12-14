## Run a review

From the repository root, run `python3 panel/demo.py`. A and B pass. C reads a truncated fixture, so its last heading fails. The demo succeeds only when that happens.

For a real round fill in [the brief](brief.md), select the common scale plus one [rubric](rubrics.md) and save your own config outside the repository.

```json
[
  {"vendor":"A","command":["review-a"],"home":"~/review-a"},
  {"vendor":"B","command":["review-b"],"home":"~/review-b"},
  {"vendor":"C","command":["review-c"]}
]
```

Run `python3 panel/review.py document.md filled-brief.md rubric.md config.json`. Use three different providers and trusted noninteractive commands. Each receives the same instructions on stdin and three files in its own temporary working directory. Read [the wire prompt](review.py) and [sample response](fake.py) for JSON fields 0–6. Use ATX headings. The summary reports any missing dedicated home. Configure tool-specific home overrides in your wrapper as needed.

The parent holds replies until all three exit. Separate working directories prevent accidental sharing. Commands run under your account and can still access other paths. For untrusted tools enforce a separate OS sandbox per reviewer. Inspect the printed private temporary directories after use. Exit 2 means at least one review needs a rerun. Only merge verified ledgers into the empty summary tables. A matching heading checks for truncation, without proving comprehension.

Run tests with `python3 -m unittest discover -s panel`.
