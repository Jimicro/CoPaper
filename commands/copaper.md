---
description: Research partner. Takes one study from topic to paper with you — one adaptive question at a time, separate reviewer agents, every decision logged. Reviewed and revised in rounds. `/copaper report` builds the research-automation report from the logs.
argument-hint: "[what you want to research, a folder with existing material, or: report]"
---

Invoke the `copaper` skill with the user's arguments: $ARGUMENTS

Run it as specified there. Do NOT start researching or writing code on your own.

- If the argument is `report` (or the same word in the user's language), build the research-automation report from `run/state.json` and `run/logs/` as the skill's `report.md` describes, and stop.
- If `run/state.json` exists, show a one-line status and continue from the recorded stage.
- Otherwise open with the dual entry point ("describe it, or point me to existing material"), then ask one adaptive question at a time with options, screen every answer through the four checks (Unambiguous · Verifiable · Complete · Consistent), and move through the seven stages: Topic, Survey, Plan, Experiments, Conclusions, Paper, Review and revision. A separate agent audits the experiment before the paper is written. In the review stage, four reviewers run as separate subagents and receive file paths only; every finding is answered in a response letter and re-reviewed.

Talk to the user in the language they use. Log every question and choice as you go.
