<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-08/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 8 · CI passes while a changed vote counts for the wrong choice

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-08//EX-01

1. Run the baseline tests · 10 min

Draft exercise.
No implementation available.

Check out the revision from the supplied passing workflow.
Run its Python tests locally with the original fixture.

Match the local revision to the workflow commit and record the voting test result before editing any assertions.

**Required capabilities**

Not specified yet.

### EX@LAB-08//EX-02

2. Read the passing workflow · 20 min

Draft exercise.
No implementation available.

Use the supplied green workflow run, its reports and the matching source revision.

Match the voting requirement to the workflow steps and static reports.
Replay a switch and check how the total-only assertion handles A=2, B=0 when the expected counts are 1/1.

Explain what the green run establishes and give a case it leaves untested.

**Required capabilities**

Not specified yet.

### EX@LAB-08//EX-03

3. Test each choice · 35 min

Draft exercise.
No implementation available.

Check out the faulty revision with its total-only test.
Start with two A votes in an open poll and switch one to B.

Adapt the Python assertion to check both choices.
Replay the switch through closure and match the failure to staging logs.
Run the updated workflow against the faulty behavior.

Show the failing assertion and the matching request.
Which difference was invisible to the original check?

**Required capabilities**

Not specified yet.

### EX@LAB-08//EX-04

4. Compare the candidate repairs · 35 min

Draft exercise.
No implementation available.

Use the supplied faulty revision, two patches and a two-voter fixture.
Derive the expected count for each choice before testing.

Run each supplied repair on fresh fixtures with switches in both directions.
Use the same per-choice checks for both candidates.

Compare expected and observed counts for every run.
Justify which repair to keep and describe a remaining gap.

**Required capabilities**

Not specified yet.

## Other requirements

- Run a total-only check and a per-choice assertion against repeatable switches in both directions.
  Include the workflow, browser replay through closure, staging events and two candidate repairs.
  Supply the fixtures so students can focus on what each check detects.
- Check · CHECK@QUIZ-08//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-08//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-08//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-08//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-08//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-08//EX-01 lacks a lab implementation.
- EX@LAB-08//EX-02 lacks a lab implementation.
- EX@LAB-08//EX-03 lacks a lab implementation.
- EX@LAB-08//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
