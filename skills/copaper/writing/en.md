# Paper-writing rules (English)

Follow these when the paper is written in English. After the draft is complete, run the checklist in the last section.

## 0. Before writing: the narrative

A paper delivers one to three claims and the evidence for them. Everything else is there to support that.

- First compress it into three or four sentences: what the problem is, why it matters, what was shown, why to believe it.
- The claims must share one theme. Do not collect unrelated results.
- Cut what does not support the narrative. Not every experiment that was run belongs in the paper.
- The reader knows the field but meets this work cold. They should be able to state the claims after reading only the introduction.

## 1. What each section must contain

**Abstract** (one paragraph, four to six sentences)
- The problem, where existing methods fall short, the proposal, and the key result as a number — in that order.
- Nothing that is not in the body. No citations. Spell out abbreviations.

**Introduction**
- Motivation: where the problem arises and why it needs solving.
- Problem definition: input, output, and how success is judged, in one paragraph.
- Where existing methods fail, shown with a number or a case.
- Introduce the problem with one concrete example. Do not open with generalities.
- Contributions: about three items. Each is specific and refutable and points to the section or table that backs it — not "we propose a new method" but "raises accuracy on blurred inputs from 71% to 78% (Table 1)".
- No "the rest of this paper is organized as follows" paragraph. Contributions that point to sections do that job.

**Related work**
- Do not list papers. State what each line of work shares with this study and where this study differs.
- Cite only verified sources.

**Method**
- Intuition first, detail second. Start from an example, then give the general form.
- One figure showing the whole pipeline.
- Enough detail to reimplement: algorithm or equations, and settings.
- One paragraph on what differs from existing methods.

**Experiments**
- Data: source, size, how it was split. Say so when data is synthetic or simulated.
- Environment: CPU, GPU, operating system, framework versions.
- Baselines and the setting used for each.
- Quantitative results in tables or plots, with confidence intervals or test results.
- Qualitative results: cases that worked and cases that did not.
- Analysis: tell the reader what to take from each table and figure. Discuss why the method succeeds or fails.

**Conclusion**
- Restate only the claims the results support.
- Limitations and future work. Keep the conditions where the method loses.

## 2. Claims and evidence

- Every claim carries its evidence: a table, a figure, a section, or a citation.
- Numbers come from result files. Do not retype them by hand.
- Match the strength of each claim to its evidence.

| Evidence | Wording it allows |
|---|---|
| One or a few cases | "there exist cases where …" |
| Holds across most conditions tested, with statistics | "across the N conditions tested, …" |
| Holds only under some conditions | "under conditions A and B, …" |
| Suggestive, not tested directly | "the results suggest …" — and say it was not tested |

- Label any analysis that was not in the plan as post hoc.
- State the rule by which qualitative examples were chosen. Do not show only the ones that look good.
- Replace evaluative words ("significantly", "remarkably", "state-of-the-art") with the number. Use "significant" only for a statistical test, and give the test.
- Do not present what was not tested as a finding. If it is a conjecture, call it one.

## 3. Sentences

- One idea per sentence. Split long ones.
- Prefer the active voice with a concrete subject.
- Call the same thing by the same name throughout. Do not vary terms for style.
- Define an abbreviation at first use.
- Define a term before using it.
- Cut announcements ("It is worth noting that", "As follows:", "In this section we will"). Say the thing.
- Leave out the story of the work ("we first tried", "due to limited time"). State limitations as facts in the limitations paragraph.
- Past tense for what was done; present tense for what the results show.

## 4. Tables and figures

- Decide the single point each figure or table must make, and design it so that point stands out. Highlight the key line or value.
- Do not rely on colour alone. Avoid red-green contrasts.
- Every table and figure is referenced by number in the text.
- A caption stands on its own: what is shown, axes, units, what bold means.
- Align decimal places. Bold only the best value.
- Numbers in the text match the tables.
- Text inside figures is close to body-text size.

## 5. Citations

- Include only sources whose title, authors, year, and venue were verified on the source's own page.
- Check that the cited statement is actually in the source.
- An unverified source is left out and reported to the human.

## 6. Checklist

- [ ] The claims can be stated after reading only the introduction
- [ ] Nothing in the paper fails to support the narrative
- [ ] Each claim is worded no more strongly than its evidence
- [ ] Post hoc analyses are labelled
- [ ] Numbers in the abstract match the body and tables
- [ ] Each contribution is specific, refutable, and points to its evidence
- [ ] A pipeline figure exists
- [ ] Data source, environment, and baseline settings are stated
- [ ] Both quantitative and qualitative results are present
- [ ] Every table and figure is referenced in the text
- [ ] Conditions where the method loses, and limitations, are stated
- [ ] Synthetic or simulated data is labelled
- [ ] No object is called by two names
- [ ] No abbreviation is used undefined
- [ ] No evaluative words without a number
- [ ] Every reference is in the verification log
- [ ] Page count is within the limit; no table or figure is cut off
