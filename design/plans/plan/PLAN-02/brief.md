<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-02/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 2 · The teacher still sees the wrong poll results after a merge

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-02//EX-01

1. Start the baseline · 10 min

Directory in the pinned lab · `lab-02/lab/exercises/exercise-01`

- ACT@LAB-02//EX-01//baseline · 10 min — Identify the baseline and follow both links from the list.

**Required capabilities**

- CAP@LAB-02//EX-01//baseline — Run the parent of the faulty release on loopback with the SHA visible on the list and both results pages.

### EX@LAB-02//EX-02

2. Trace the regression · 25 min

Directory in the pinned lab · `lab-02/lab/exercises/exercise-02`

- ACT@LAB-02//EX-02//trace · 25 min — Trace Ana’s overwrite and compare both responses with the parent and the supplied diff.

**Required capabilities**

- CAP@LAB-02//EX-02//trace — Commit change.patch on top of the working parent so both labels lead to 18 while the switch check still passes.

### EX@LAB-02//EX-03

3. Review the correction · 35 min

Directory in the pinned lab · `lab-02/lab/exercises/exercise-03`

- ACT@LAB-02//EX-03//review · 35 min — Apply the reverse patch, test both links, review in pairs and match each push log to its commit.

**Required capabilities**

- CAP@LAB-02//EX-03//review — Expose a protected fork, the reverse patch and Tally push runs for both branch and merge with checkout IDs and switch output.

### EX@LAB-02//EX-04

4. Check staging · 30 min

Directory in the pinned lab · `lab-02/lab/exercises/exercise-04`

- ACT@LAB-02//EX-04//staging · 30 min — Compare the laptop responses before and after deploying the merge to the VM.

**Required capabilities**

- CAP@LAB-02//EX-04//staging — Route the laptop staging URL to VM loopback port 8002 and run first the fault then the merge from the same checkout with immutable votes.

## Other requirements

- Stage README.md, polls.py, check.py, lab.py, .github/workflows/tally.yml and lab/exercises/exercise-02/change.patch with the generated pages.
  Commit this working baseline on main, run git apply --index lab/exercises/exercise-02/change.patch and commit the regression separately.
  Publish both commits with the fault at main and give students its full SHA.
  The reverse patch is the only correction.
  Provide Python 3.10+, Git, Actions, protected student forks, reviewers and an SSH-accessible VM with HTTPS routed to loopback port 8002.
  Keep a prepared merged fork with approval and push logs for standalone staging.
  Stop with Ctrl+C and restart either commit to reset the fixed vote histories.
- Lecture · opening-incident — Show the two release commits and the live list SHA.
- Lecture · trace-link — Serve the fault and run check.py beside both browser responses.
- Lecture · prepare-change — Project the protected fork, approval, diff, two Tally logs and a skipped step.
- Lecture · verify-deployment — Use the staging route and both deploy commands with an unchanged checkout.
- Lecture · compare-direct-push — Print both histories with the target and reviewer fields marked.
- Check · CHECK@QUIZ-02//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-02//q5 — Use the printed alternatives.

## Gaps and verification

- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
