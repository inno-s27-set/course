<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-10/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 10 · Investigate a fault and justify a repair

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-10//EX-01

1. Complete the final quiz · 15 min

Draft exercise.
No implementation available.

Answer four questions on Week 9 and one on Weeks 1–8 individually under supervision.
Do not use AI assistance, consult peers or share exam work.

Submit your answers before starting the investigation.

**Required capabilities**

Not specified yet.

### EX@LAB-10//EX-02

2. Verify the exam workspace · 15 min

Draft exercise.
No implementation available.

Follow the [workspace setup](../../../../labs/lab-10/lab/setup.md#prepare-the-copies) to prepare the faulty copy and both repair copies.

After submitting the quiz, work individually under supervision.
Check the supplied revision and seed in your own working copy.

Confirm that you can start the application and have separate copies for both repairs.
Preserve the starting state for comparison.

**Required capabilities**

Not specified yet.

### EX@LAB-10//EX-03

3. Investigate the failure · 75 min

Draft exercise.
No implementation available.

Run the [two cases](../../../../labs/lab-10/lab/setup.md#run-the-cases) and [match a request](../../../../labs/lab-10/lab/setup.md#match-a-request) in OpenObserve.

Use a clean copy of the assigned faulty revision with its seed and the two supplied cases.

Work individually under supervision without AI assistance, peer help or sharing exam work.
Reproduce the failure and comparison case.
Match observations across a component boundary for the same request and test competing explanations.

Record the revision, inputs and observations.
Explain which evidence distinguishes the causes.

**Required capabilities**

Not specified yet.

### EX@LAB-10//EX-04

4. Justify and submit a repair · 75 min

Draft exercise.
No implementation available.

Follow the [repair procedure](../../../../labs/lab-10/lab/setup.md#compare-repairs) to apply the patches and preserve the evidence.

Use the assigned faulty revision, seed, failure and comparison cases, and both supplied patches.
Record a fresh baseline for each case.

Work individually under supervision without AI assistance, peer help or sharing exam work.
Test both candidates in separate copies of the same faulty revision with identical starting data.
Choose an input that distinguishes them and verify your chosen repair on both original cases.

Submit your report and applied repair before leaving.
Include the predictions, observations and reason for your choice.

**Required capabilities**

Not specified yet.

## Other requirements

- Supply working source, fault changes, both candidate repairs and a comparison input.
  Support matching observations across a boundary for the same request.
- Restore the same faulty revision and seed in separate copies for each candidate.
  Students justify a distinguishing input and verify the chosen repair on the failure and comparison cases.
  Preserve their edits and evidence.
- Check · CHECK@QUIZ-10//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-10//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-10//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-10//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-10//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-10//EX-01 lacks a lab implementation.
- EX@LAB-10//EX-02 lacks a lab implementation.
- EX@LAB-10//EX-03 lacks a lab implementation.
- EX@LAB-10//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
