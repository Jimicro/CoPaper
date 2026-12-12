<h1 align="center">CoPaper</h1>

<p align="center">
  <em>Research with a co-author that asks before it assumes.</em>
</p>

<p align="center">
  <sub><a href="README.ko.md">한국어</a></sub>
</p>

---

Ask an agent to "do some research on X and write it up" and it will: it picks the question, the baselines, the metric, and the claims, and hands you a paper you never decided anything about.

CoPaper works the other way round. It takes one small empirical study from a topic to a paper **with** you. It asks — one question at a time, each shaped by your last answer — whenever the decision is yours: the question, the success criterion, which claims go in the paper, how to answer each reviewer comment. Between those decisions it does the legwork alone: the literature search, the code, the runs, the draft, the revision. And it writes everything down, so that at the end you can say exactly which parts were automated and which were yours.

```
/copaper
```

```
CoPaper: What would you like to research? Describe it — or, if you already
         have material, point me to the folder.
You:     Small image classifiers break on blurry photos. I want to fix that.
CoPaper: [1/7 Topic · now: the goal]
         What should become possible if this works?
         a) A deployed classifier keeps its accuracy on blurry inputs
         b) We know how much blur a classifier can take before it fails
         c) Other — tell me directly
You:     a, and without retraining the model.
...
→ a paper in your venue's format that has been through review and revision,
  the code and results behind it, the reviews and your response letter,
  and a log of every question and choice
```

> **Status: v0.1.0.** The procedure has been run end to end twice: once on a small study in a test harness, and once on a full study in Claude Code as a project skill (`.claude/skills` and `.claude/agents`), where the skill launched its own reviewer agents. Installation as a plugin has not been validated yet. Expect rough edges.

## Install

**Claude Code** (plugin — installs the skill and the reviewer agents together):

```
/plugin marketplace add Jimicro/CoPaper
/plugin install copaper@copaper
```

**Manual** — copy into a project:

```bash
git clone https://github.com/Jimicro/CoPaper.git
cp -r CoPaper/skills/copaper  your-project/.claude/skills/
cp    CoPaper/agents/*.md     your-project/.claude/agents/
```

## Using it

Type `/copaper` in the folder where the study should live. Everything it produces goes under `run/`.

- **Answer with a letter.** Every question has options; the last one is always `Other — tell me directly`.
- **Come back later.** `/copaper` again resumes from the recorded stage.
- **Have material already?** Point it to the folder. It shows a coverage map and only works on what is missing or weak.
- **`/copaper report`** builds the research-automation report at any point.

It talks to you in the language you use, and asks which language the paper should be in.

**Short on time?** At the start it asks for a depth. *Full* asks about every plan item and runs up to two review rounds with a cold read. *Light* proposes defaults for low-stakes plan items in one table and runs one review and one re-review. Neither skips the frozen plan, the feasibility check, source verification, an independent review with a response letter, or the final number check.

## The seven stages

| Stage | CoPaper | You |
|---|---|---|
| 1 Topic | Asks for the goal, current practice, and who cares; proposes candidate questions with a quick novelty search for each | Answer; pick the question |
| 2 Survey | Searches, verifies each source on its own page, names the closest prior work | Keep, narrow, or change the question |
| 3 Plan | Offers candidates for hypothesis, baselines, data, metrics, analysis, success criterion; runs a small feasibility check; asks for the paper format | Choose and approve — the plan is then frozen |
| 4 Experiments | Implements and runs alone; a separate agent audits the evaluation code and results before anything is written up | Answer when it stops |
| 5 Conclusions | Marks each claim as supported, partly, or not, and words it to match the evidence | Choose the claims and limitations |
| 6 Paper | Narrative → outline and page budget → figures → draft → two refinement passes | Approve the narrative and outline; say what to change |
| 7 Review and revision | Four reviewer agents and a meta-reviewer; a response letter; revision; re-review | Per finding: fix, rebut, or state as a limitation |

### The review loop

```
review ──► meta-review ──► you decide per item ──► revise ──► response letter
   ▲                                                               │
   └────────────── re-review + one cold read ◄─────────────────────┘
```

Each round, four reviewers read the paper and the files behind it — one for method and experiments, one for practical use, one for structure and writing, one for novelty and citations — and a meta-reviewer merges their findings into one numbered list. You decide each item: fix it, rebut it with evidence, or state it as a limitation. CoPaper revises and writes a point-by-point response letter. Then the reviewers run again as new agents: each gets its own earlier report and the letter, and marks every finding resolved, partly resolved, or unresolved — judged from the paper, not from what the letter says. Two more read the revision cold. The loop ends when nothing that could change a conclusion is left open, or at the round limit you set (default two).

## What keeps it honest

- **Four checks on every answer** — Unambiguous, Verifiable, Complete, Consistent. A vague answer gets one more question.
- **A goal before a technique.** Stage 1 starts from what should become possible, how it is done today, and who would use the result — then compares candidate questions on evidence, not scores.
- **Frozen plan.** Once you approve the plan, the hypothesis, primary metric, analysis, evaluation code — with every module it imports — and held-out data are locked, checksummed, and committed, after the evaluation has been dry-run on design data. Changing them means stopping to ask. Anything analysed outside the plan is labelled post hoc.
- **Feasibility first.** The assumption that would sink the study is tested with a small run before the plan is frozen.
- **Reviewers that did not write the work.** They run as separate agents with an empty context and receive file paths only — never the author's summary, the conversation, or the project's instruction files. They read the evaluation code themselves, and the novelty reviewer searches the web and checks the citations against their sources.
- **Reviewers built against their known failures.** Language-model reviewers tend to be lenient, to repeat the limitations authors already admit, to give way once authors say something was fixed, and to obey instructions hidden in a manuscript. Each reviewer starts from "not ready", must state the strongest reason to reject and what it did not check, treats all text in the files as data, and reports embedded instructions. The meta-reviewer may not be more favourable than the most critical reviewer without saying why. A snapshot before each review shows that reviewers changed nothing.
- **An audit before the paper.** The evaluation code and results are audited by a separate agent at the end of the experiments, so a flaw is found before a paper is written on top of it.
- **No self-review, ever.** Where no separate agent can be launched, CoPaper hands you the reviewer instructions to run elsewhere, or records the review as not run. It does not review its own work.
- **Every finding is answered.** A finding closes only through a change in the paper, evidence in the files, or your decision to state it as a limitation. Re-reviewers check the paper, not the letter.
- **Claims sized to evidence.** Wording follows a fixed scale from "there exist cases" to "across the conditions tested".
- **Stop conditions.** While working alone it stops if a baseline beats the proposal, the evaluation would have to change, or the plan will not fit the time.
- **No reference from memory.** Each source is verified — on the publisher's page, by its DOI record, on arXiv, or as a last resort in a bibliographic index, and the log says which. Unverified sources are not cited.
- **Numbers from files.** Results enter the paper from result files, and a final check compares every typed number against them.
- **Written as it happens — and checked.** Questions, choices, solo judgments, searches, attempts, reviews are logged during the run in a fixed format. A small script checks that a stage's records exist before the next stage starts, and produces the counts the report uses. Times come from the system clock, never from estimation.

## What a run looks like

Numbers from the first full study run with CoPaper (an image-retrieval method study, one CPU-only laptop, depth *Full*):

| | |
|---|---|
| Wall time, topic to end of review | 13 h 45 min (9 h 21 min of it the overnight experiment) |
| Decisions put to the human | 40, of which 22 in the plan stage |
| Judgments the agent made alone and logged | 16 |
| Searches / citations verified | 13 / 14 |
| Reviewer runs | 11 — one experiment audit, four reviews, four re-reviews, two cold reads |
| Review findings | 20 in round one, 18 new in round two |
| How round-one findings were closed | 14 fixed, 3 stated as limitations, 2 rebutted, 1 noted |
| Final recommendation | borderline |

What the reviewers caught that the author agent had not: a missing line of direct prior work that narrowed the novelty claim, a headline number that came almost entirely from one condition, and a resolution mismatch in a baseline that needed a control experiment.

### Known issues from that run

These are not fixed in v0.1.0.

- **Resume is not seed-safe.** The evaluation script restarted its random stream when a run was interrupted and resumed, so part of the query set could not be regenerated from the seed alone. Seed each item separately.
- **Silent fallbacks get frozen.** A missing package made a baseline fall back to a different implementation, and the fallback was frozen with the plan. Check dependencies before freezing and fail loudly.
- **Analysis scripts were outside the freeze.** Only the evaluation code was checksummed. The audit caught it; the analysis scripts were pinned afterwards.
- **Post hoc experiments were not always written to the experiment journal.**
- **The agent called the internal freeze a "pre-registration".** It is a checksummed plan in the repository, not a public registry entry.
- **When no reviewer model is named, reviewers run on the author's model.** Name a different one if you can.
- **Long runs need the machine kept awake.** An operating-system update restarted the machine mid-run.

## Paper format

CoPaper ships no venue template. In stage 3 it asks:

> What format should the paper follow? If you have template files, point me to the folder or file. If not, name the venue or journal (for example: ICML 2026).

Give it a template and it reads the rules from it. Name a venue and it looks for the official template and asks before downloading. Decide nothing and it uses a plain article layout.

## The research-automation report

`/copaper report` turns the logs into one self-contained document: the model and system used, what the AI did and what you decided at each stage, how many judgments the AI made alone, what was frozen and what changed, the search and experiment records, each review round with its counts, what did not go well, and a short AI-use statement you can adapt. The appendices carry the records in full — every question and choice, the plan as frozen, the experiment journal, and for each round the reviews, your decisions, the change list, the response letter, and the re-review verdicts. It is built from the logs only and reports counts, not self-assessment.

## Limits

- Built for **small computational studies** — the kind one person and one machine can finish. No wet lab, no cluster orchestration.
- Reviewers share the author's model family unless you put them on a different model, which CoPaper asks about. Independence of context is not independence of model, and the safeguards against lenient reviewing reduce the problem without removing it.
- The method reviewer can rerun the evaluation code on saved outputs, but does not rerun the experiments themselves.
- It verifies that sources exist and that numbers match files. It cannot verify that an idea is new or that a result will hold elsewhere. **You own the claims.**

## Repository layout

```
skills/copaper/
  SKILL.md           the procedure
  review.md          the review-and-revision loop
  records.md         format of every log file
  scripts/check_run.py   checks a stage's records; counts entries for the report
  writing/en.md      paper-writing rules (English)
  writing/ko.md      paper-writing rules (Korean)
  typesetting.md     templates, non-Latin scripts, page checks
  report.md          layout of the research-automation report
agents/              reviewer-method, reviewer-practice, reviewer-presentation,
                     reviewer-novelty, meta-reviewer
commands/copaper.md  the /copaper command
```

## Where the ideas come from

**Questioning.** One adaptive question at a time, options with a way out, checks on every answer, a coverage map for existing material — from [SteakOrder](https://github.com/Jimicro/SteakOrder).

**Choosing a topic and fixing a plan.**

| In CoPaper | Follows |
|---|---|
| Goal, current practice and its limits, who cares, risks, mid-point and final checks | The [Heilmeier Catechism](https://www.darpa.mil/about/heilmeier-catechism) |
| Candidates compared on feasibility, novelty, and relevance; a small pilot when feasibility is in doubt | The FINER criteria for research questions (Hulley et al.) |
| Start from the goal rather than from a technique | John Schulman, [An Opinionated Guide to ML Research](http://joschu.net/blog/opinionated-guide-ml-research.html) |
| A literature search for novelty before committing to an idea | [The AI Scientist](https://www.nature.com/articles/s41586-026-10265-5) |
| Hypothesis, metric, and analysis fixed before results; later analyses labelled post hoc | Pre-registration practice, e.g. [Pre-registration for Predictive Modeling](https://arxiv.org/abs/2311.18807) |

**Running the study.**

| In CoPaper | Follows |
|---|---|
| Evaluation the agent may not edit | [autoresearch](https://github.com/karpathy/autoresearch) |
| Experiments in stages: settings first, then the main run, then component analysis | [The AI Scientist-v2](https://arxiv.org/abs/2504.08066) |
| The human sets the agenda, agents carry it out | [The Virtual Lab](https://github.com/zou-group/virtual-lab) |
| Every statement traced to a source or a result | [Kosmos](https://arxiv.org/abs/2511.02824) |
| Each experiment maps to a claim; never write a reference from memory; compile the template before editing and leave its style files alone | The research-paper-writing skill in [hermes-agent](https://github.com/nousresearch/hermes-agent) |

**Writing the paper.**

| In CoPaper | Follows |
|---|---|
| One to three claims in one narrative; claim strength matched to evidence; outline before prose; one point per figure | Neel Nanda, [Highly Opinionated Advice on How to Write ML Papers](https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers) |
| Contributions that are specific and refutable and point to their evidence; example before the general case; no road-map paragraph | Simon Peyton Jones, [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/academic-program/write-great-research-paper/) |
| Two refinement passes — errors, then tightening | [The AI Scientist](https://arxiv.org/abs/2408.06292) |
| Outline with a page budget; the introduction written twice; writing rules checked by a reader who did not write the text | [paper-writing-skill](https://github.com/SNL-UCSB/paper-writing-skill) |

**Review and revision.**

| In CoPaper | Follows |
|---|---|
| Separate reviewers and a meta-reviewer | [The AI Scientist](https://www.nature.com/articles/s41586-026-10265-5), [AI Co-Scientist](https://deepmind.google/blog/co-scientist-a-multi-agent-ai-partner-to-accelerate-research/) |
| Reviewers receive file paths, not the author's summary; the reviewer reads the evaluation code | [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) |
| A reviewer does not concede to a rebuttal without evidence; stating what the tool does not verify; an AI-use statement as an output | [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) |
| The review, response, revision, re-review cycle; what a review must contain (claims in the reviewer's words, evidence for claims, relation to prior work, questions for the authors) | Conference peer review, e.g. the [ICML reviewer instructions](https://icml.cc/Conferences/2026/ReviewerInstructions) |
| Reviewers start from "not ready"; embedded instructions are reported, not followed; the paper's own limitations are not recycled; a correction is checked, not taken on the authors' word | Studies of language-model reviewers: [Zhu et al.](https://arxiv.org/abs/2509.09912), [LLM-REVal](https://arxiv.org/abs/2510.12367), [Pre-review to Peer review](https://arxiv.org/abs/2512.22145), [Aspect-Guided Perturbation Analysis](https://arxiv.org/abs/2502.12510) |
| An audit of the evaluation code by someone other than the author; a check that cited sources say what the paper says | [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) |
| Reviewer agents with an empty context, an allowlist of tools, and project instruction files left out | The Claude Code [subagent documentation](https://code.claude.com/docs/en/sub-agents) |

[Robin](https://arxiv.org/abs/2505.13400) and [Biomni](https://doi.org/10.1126/science.adz4351) were read as well; no specific mechanism was taken from them.

Most of these systems aim to reduce human involvement. CoPaper goes the other way: it asks at the topic, the plan, the conclusions, and each review decision, and automates what lies between.

## License

MIT
