<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-02/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 2 · The teacher still sees the wrong poll results after a merge

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-02//EX-01

1. Run the local app · 10 min

Draft exercise.
No implementation available.

Check out the supplied revision and start the local app.
Open the poll list and locate both results links.

Record the revision and the two poll IDs.
Leave the links unchanged for the trace.

**Required capabilities**

Not specified yet.

### EX@LAB-02//EX-02

2. Trace the wrong results link · 25 min

Draft exercise.
No implementation available.

Start the supplied faulty revision with both polls and the full branch history.

Predict the Python tally after a voter switches choices and run the test.
Follow both poll links and trace the wrong destination through the branch history.

Identify a revision where both links worked and show the change that affected the destination.

**Required capabilities**

Not specified yet.

### EX@LAB-02//EX-03

3. Review the link correction · 35 min

Draft exercise.
No implementation available.

Start from the supplied branch with the wrong results link and the two expected poll destinations.

Check branch protection on main in your lab repository.
Correct the link on a branch and test both destinations locally.
Inspect the pull request diff and its CI run before merging after review.

Record both destinations and the revision tested by CI.
Which behavior did the workflow check?

**Required capabilities**

Not specified yet.

### EX@LAB-02//EX-04

4. Verify the deployed revision · 30 min

Draft exercise.
No implementation available.

Use the prepared repository with the fix merged into main and the old build still on staging.

Compare the revision serving staging with the merged revision on main.
Deploy main to staging and follow both links again.

Show the running revision before and after deployment.
Explain why the teacher could still see the wrong page after the merge.

**Required capabilities**

Not specified yet.

## Other requirements

- Supply two results links, a small Python tally test and a branch history that reveals the wrong destination.
  Make the deployed revision visible so students can distinguish a merged fix from a deployed fix without tracing the backend.
- Check · CHECK@QUIZ-02//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-02//EX-01 lacks a lab implementation.
- EX@LAB-02//EX-02 lacks a lab implementation.
- EX@LAB-02//EX-03 lacks a lab implementation.
- EX@LAB-02//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
