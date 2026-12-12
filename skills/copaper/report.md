# Research-automation report

Produced by `/copaper report`. One self-contained document that records how the study was carried out and how much of it was automated. It has no page limit. It can be produced at any point of a run; stages not yet reached are listed as not reached.

## Source rule

Build the report **only** from `run/state.json`, `run/logs/`, `run/review/`, and the numbered stage files in `run/`. Do not write from memory of the conversation. If a section has no record behind it, write "no record" — do not fill it in.

Counts come from `python <skill folder>/scripts/check_run.py run --counts`, which reads the files; use its output as is and do not estimate. For anything it does not count, write a short script. Do not judge the quality of your own work: no "worked well", "high quality", "successfully". Give counts, times, and what happened. Interpretation is left to the human.

The appendices carry the records **in full**, copied from the files — not summarised and not linked. The body summarises and points to the appendix.

Write in the paper language chosen in stage 3 (default: the conversation language). Save as `run/report/automation_report.md`; typeset to PDF if the human asks.

## Body

1. **Run overview** — research question; model and system used, and whether the model name came from the environment or from the human; depth (Full or Light); this skill and the reviewer agents; hardware and software versions; start, end, and time per stage; when the plan was frozen.
2. **Stage-by-stage record** — for each of the seven stages: what the AI did, what the human decided, output files. Mark reused material as reused and skipped stages as skipped.
3. **Degree of automation** — a table per stage: number of questions put to the human, number of judgments the AI made alone (from `run_log.md`), number of stops under a stop condition and which condition.
4. **Topic and plan** — candidate questions considered and the one chosen; the feasibility check and its outcome; what was frozen; every later change to the frozen plan and its reason; which analyses were post hoc.
5. **Survey** — number of searches; sources verified, verified via an index only, and dropped, with reasons; how many were read in full and how many by abstract only.
6. **Experiments** — number of attempts, planned versus post hoc, abandoned attempts, the mid-point check, errors and how they were handled; the experiment audit's verdict and what was fixed because of it.
7. **Paper** — the approved narrative and outline; what the two refinement passes changed (counts by kind of fix).
8. **Review and revision** — which model each reviewer ran on, and whether the reviews ran in this session or outside it; whether any reviewer read files it was not given; whether any reviewer altered files and what was done; any embedded instruction a reviewer reported; per round: number of findings per reviewer and by rank; the novelty reviewer's citation check (confirmed, not confirmed); whether the method reviewer recomputed the primary metric or only compared files; how many items were decided one by one and how many in a table; the human's decisions (fix / rebut / limitation) as counts; re-review verdicts (resolved / partly / unresolved) as counts; new problems found by the cold read; how each reviewer's recommendation moved between rounds. End with what remained unresolved.
9. **Verification** — result of the typed-number check; citation verification status; the output of `check_run.py --stage N` for each stage, including any record marked "not recorded"; anything still unverified.
10. **What did not go well** — failures, AI errors the human corrected, places where the procedure had to be bent, and what should change in the skill.
11. **Limits of this record** — whether reviewers shared the author's model family (independent context is not an independent model); language-model reviewers are known to be lenient and the safeguards reduce this without removing it; what the logs cannot show (for example, anything decided outside the conversation).
12. **AI-use statement** — two or three sentences the author can adapt for a venue's disclosure requirement, stating which parts were done by AI and which decisions were the human's.

## Appendices (full text)

- **A. Human input** — the first prompt verbatim, then every entry of `decisions.md` in order.
- **B. Solo judgments** — `run_log.md`.
- **C. Survey records** — `searches.md` and `citations.md`.
- **D. Plan** — `03_plan.md` as frozen, and the change log if any.
- **E. Experiment journal** — `experiments.jsonl` rendered as a table.
- **F. Review** — the experiment audit; then for each round, in order: reviewer instructions and paths given, each review, the meta-review, the human's decision per item, the change list, the response letter, the re-review verdicts.
- **G. Verification** — `verify.txt`.

## Short version

If the human needs a fixed-length version (for example two pages), derive it from the full report: body sections 1, 2 as a table, 3, 8 as counts with two or three representative findings, and 10. Add nothing that is not in the full report.
