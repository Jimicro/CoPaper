# Record formats

Every record is written when the thing happens. `scripts/check_run.py` and the report count entries by the markers below, so keep the heading patterns and the field labels **exactly as shown, in English**, whatever language the content is in.

Times are read from the system clock (`date -Iseconds`), never estimated.

## run/state.json

```json
{
  "question": "one-sentence research question",
  "depth": "full",
  "model": "name of the model",
  "model_source": "environment",
  "system": "the agent environment the run is in",
  "paper_language": "ko",
  "plan_frozen_at": "2026-01-01T10:00:00+09:00",
  "review_round_limit": 2,
  "stages": {
    "1": {"name": "Topic", "status": "done", "start": "…", "end": "…"},
    "2": {"name": "Survey", "status": "in_progress", "start": "…"}
  }
}
```

`status` is one of `not_reached`, `in_progress`, `done`, `skipped`, `reused`. `model_source` is `environment` or `human`.

## run/eval/FROZEN.sha256

Written at the freeze, in `sha256sum` format: one line per frozen file — the plan, the evaluation script, every module it imports, every file it reads (the held-out item list, settings it loads).

```
<sha256>  03_plan.md
<sha256>  eval/evaluate.py
<sha256>  eval/common.py
<sha256>  eval/heldout_items.json
```

## run/paper/_rules/format.md

The format sheet given to reviewers. Facts only, no argument for the paper.

```
- Template: ICML 2026 (folder run/paper/)
- Length: body 4 pages; references and the impact statement do not count
- Language: Korean
- Authors: anonymous
- Left out for length, agreed with the author: pipeline figure
```

## run/logs/decisions.md

Starts with the first prompt, verbatim:

```
## First prompt
<the user's first message of the run, unedited>
```

Then one entry per question, in order:

```
### [3/7 Plan] Primary metric
- Question: What should the primary metric be?
- Options: a) top-1 accuracy  b) recall at 1% false positives  c) Other
- Choice: b
- Note: false alarms cost more in use
```

Review decisions use the round and the item number, and `Choice` is `fix`, `rebut`, or `limitation`:

```
### [7/7 Review r1] Item 4
- Question: Reviewer finding 4 (rank: confidence) — baseline B was not tuned.
- Options: a) fix  b) rebut  c) limitation
- Choice: fix
- Batch: no
```

`Batch: yes` marks an item decided in a table.

## run/logs/run_log.md

One entry per judgment made without asking, per problem, and per stop:

```
### [4/7] Input size for baseline B
- Judgment: evaluated at 288 and 576 pixels
- Reason: the plan requires one favourable setting per baseline

### [4/7] Out-of-memory in feature extraction
- Problem: batch of 64 exceeded memory
- Handling: reduced to 16; results unaffected

### [4/7] Baseline ahead of the proposal
- Stop: a baseline beats the proposed method
```

## run/logs/searches.md

```
### [2/7] image copy detection benchmark
- Returned: 10 results; kept 2 (keys: disc21, sscd)
```

## run/logs/citations.md

```
### sscd
- Reference: authors, title, venue, year
- Status: verified
- Verified at: URL of the page that confirmed it
- Read: full text
- Supports: the statement in this study it is cited for
```

`Status` is `verified`, `verified-via-index`, or `dropped`. `Read` is `full text` or `abstract only`. A dropped source carries `- Reason:` instead of `Supports`.

## run/logs/experiments.jsonl

One JSON object per line:

```json
{"time": "…", "kind": "planned", "what": "region size sweep", "setting": {"sizes": [4, 8]}, "result": {"recall_at_1": 0.91}, "status": "kept", "next": "fix sizes, run held-out"}
```

`kind` is `pilot`, `planned`, or `posthoc`. `status` is `kept` or `abandoned`.

## run/review/roundN/

`reviews.md` — one section per reviewer:

```
## reviewer-method
- Model: the model this reviewer ran on
- Ran in: this session (or: outside this session, as reported by the human)
- Files unchanged after review: yes
- Read outside the given paths: none
### Instruction
<the exact text sent>
### Paths given
- run/paper/main.tex
### Report
<the full report>
```

`run/review/audit.md` (the experiment audit of stage 4) uses the same layout with a single `## reviewer-method` section.

`meta.md` — one entry per item; numbers are never reused across rounds:

```
### Item 4
- Rank: confidence
- From: reviewer-method
- Finding: baseline B was not tuned
- Recommended: fix
```

In re-review rounds each carried item also has `- Verdict: resolved` (or `partly`, `unresolved`), and new items have `- New: yes`. `Rank` is `conclusion`, `confidence`, or `wording`.

`changes.md`:

```
### Item 4
- Where: Section 4.2, Table 1
- Change: added tuned setting for baseline B; numbers updated
```

`response.md`:

```
### Item 4
- Point: baseline B was not tuned
- Decision: fix
- Response: tuned on design data (Section 4.2); Table 1 updated
```

## run/logs/verify.txt

One line per number typed in the paper: location, value in the paper, value in the result file, `match` or `MISMATCH`.
