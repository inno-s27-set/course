<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-07/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 7 · Why does Ana’s vote still count for A after the total is fixed?

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-07//EX-01

1. Run and verify the application · 10 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-01`

- ACT@LAB-07//EX-01//start · 10 min — Run Lecture Polls locally and verify the starting state.

**Required capabilities**

- CAP@LAB-07//EX-01//baseline — A clean local start provides Mira with two draft polls and emits a request ID and revision for a page load.

### EX@LAB-07//EX-02

2. Change a vote · 35 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-02`

- ACT@LAB-07//EX-02//inspect · 10 min — Predict the counts, save the starting rows, capture the switch and try to isolate the affected choice.
- ACT@LAB-07//EX-02//join · 15 min — Complete the lookup and explain which accounts and rows contribute.
  Match the request to the event and locate the write.
- ACT@LAB-07//EX-02//page · 10 min — Compare the refreshed counts with the results response and the earlier prediction.

**Required capabilities**

- CAP@LAB-07//EX-02//display — After owner closure, the voter can compare both counts in a fresh results response and the rendered page.
- CAP@LAB-07//EX-02//rows — A separate SQL session can inspect poll, voter and choice before and after the switch, join by account ID and distinguish an empty result from a query failure.
- CAP@LAB-07//EX-02//trace — The vote response and a local server event share a request ID.
  Source identifies the handler and write.
- CAP@LAB-07//EX-02//write — A voter can replace A with B in an open poll without changing another voter or poll.
  Refresh shows the saved choice.

### EX@LAB-07//EX-03

3. Explain two wrong results · 30 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-03`

- ACT@LAB-07//EX-03//predict · 8 min — Predict the stored choice under two explanations for 2/0.
- ACT@LAB-07//EX-03//compare · 12 min — Compare grouped SQL with the inputs to both faulty counts.
- ACT@LAB-07//EX-03//explain · 10 min — Reconcile the working result and the faulty output on identical choices.

**Required capabilities**

- CAP@LAB-07//EX-03//replay — From the same rows, show all choices credited to A first across polls and then within poll 17.
  Run the working tally on the filtered pair without mutating storage.
- CAP@LAB-07//EX-03//snapshot — Students can group current choices by poll and choice and compare the target rows with the full three-row snapshot.

### EX@LAB-07//EX-04

4. Compare two repairs · 25 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-04`

- ACT@LAB-07//EX-04//choose · 7 min — Choose a pair that separates the candidates.
  Predict the rule and both outputs.
- ACT@LAB-07//EX-04//judge · 10 min — Compare observed and expected counts for each function and rerun the selected candidate.
- ACT@LAB-07//EX-04//vary · 8 min — Predict both outputs for a partner’s changed input and justify a check.

**Required capabilities**

- CAP@LAB-07//EX-04//pair — Each candidate receives a fresh copy of the same chosen pair of current choices.
  Both return 1/1 for B and A.
- CAP@LAB-07//EX-04//verdict — For two matching votes, the working function credits both to that choice while the alternative still splits them evenly.
  Report total and per-choice checks separately.

## Other requirements

- Lecture · keys — Project read-only pgAdmin on a separate database.
  Reset to voters 8 and 9 with the same name and B in 41, plus voter 8 with A in 42.
- Lecture · identify — Printed rows only.
- Lecture · history — Paper history only.
- Lecture · lookup — Join accounts by voter ID.
  Change voter 8 to A in 41 and refresh in a separate session.
- Lecture · group — Group current choices for 41 and across polls.
  Verify 1/1 versus 2/1, then switch voter 9 to A in 41 and verify 2/0.
- Lecture · forecast-counts — Predict from supplied rows on paper.
- Check · CHECK@LAB-07//EX-01//baseline-check — A clean local start provides Mira with two draft polls and emits a request ID and revision for a page load.
- Check · CHECK@LAB-07//EX-02//filter-demo — A voter can replace A with B in an open poll without changing another voter or poll.
  Refresh shows the saved choice.
  A separate SQL session can inspect poll, voter and choice before and after the switch, join by account ID and distinguish an empty result from a query failure.
- Check · CHECK@LAB-07//EX-03//replay-demo — From the same rows, show all choices credited to A first across polls and then within poll 17.
  Run the working tally on the filtered pair without mutating storage.
- Check · CHECK@LAB-07//EX-04//repeat-demo — Each candidate receives a fresh copy of the same chosen pair of current choices.
  Both return 1/1 for B and A.
- Check · CHECK@LAB-07//EX-04//claim — Review the saved explanation and test inputs.
- Check · api-filter — Separate grading requirement.
  Independently reset open polls, cast two A votes in 17 and one A in 18, close both as owner and compare the deployed API counts.
- Check · api-count — Separate grading requirement.
  Use a fresh fixture per forward, reverse and combined sequence.
  Close as owner and compare both counts per poll on the submitted revision.
- Check · report — Separate grading requirement.
  Reject missing entries in the five prompts and accept complete entries without scoring reasoning.
- Check · quiz — Use supplied test inputs on paper.

## Gaps and verification

- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
