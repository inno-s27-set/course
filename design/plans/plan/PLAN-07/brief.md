<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-07/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 7 · PLAN-07

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-07//EX-01

1. Run and verify the application · 10 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-01`

- ACT@LAB-07//EX-01//start · 10 min — Run Lecture Polls locally and verify the starting state.

### EX@LAB-07//EX-02

2. Change a vote · 35 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-02`

- ACT@LAB-07//EX-02//inspect · 10 min — Predict the counts, save the starting rows, capture the switch and try to isolate the affected choice.
- ACT@LAB-07//EX-02//join · 15 min — Complete the lookup and explain which accounts and rows contribute.
  Match the request to the event and locate the write.
- ACT@LAB-07//EX-02//page · 10 min — Compare the refreshed counts with the results response and the earlier prediction.

### EX@LAB-07//EX-03

3. Explain two wrong results · 30 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-03`

- ACT@LAB-07//EX-03//predict · 8 min — Predict the stored choice under two explanations for 2/0.
- ACT@LAB-07//EX-03//compare · 12 min — Compare grouped SQL with the inputs to both faulty counts.
- ACT@LAB-07//EX-03//explain · 10 min — Reconcile the working result and the faulty output on identical choices.

### EX@LAB-07//EX-04

4. Compare two repairs · 25 min

Directory in the pinned lab · `lab-07/lab/exercises/exercise-04`

- ACT@LAB-07//EX-04//choose · 7 min — Choose a pair that separates the candidates.
  Predict the rule and both outputs.
- ACT@LAB-07//EX-04//judge · 10 min — Compare observed and expected counts for each function and rerun the selected candidate.
- ACT@LAB-07//EX-04//vary · 8 min — Predict both outputs for a partner’s changed input and justify a check.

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
- Check · CHECK@QUIZ-07//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-07//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-07//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-07//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-07//q5 — Use the printed alternatives.

## Gaps and verification

- Software behavior remains unverified in this brief.
  Check behavior on the pinned build.
