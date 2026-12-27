<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-06/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 6 · A valid vote change gets the wrong status

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-06//EX-01

1. Prepare the vote change · 10 min

Draft exercise.
No implementation available.

Start the local API under the debugger and load the supplied open poll.
Locate the corresponding staging logs.

Check that Ana has an existing vote and record the poll ID and choice before switching.

**Required capabilities**

Not specified yet.

### EX@LAB-06//EX-02

2. Trace a vote change · 25 min

Draft exercise.
No implementation available.

Run the faulty API under the debugger with Ana’s A in the open poll.
Use the matching staging fixture to switch to B.

Match Ana’s switch to the HTTP handler.
Pause locally and inspect the input, caller and service branch.
Compare the branch with the staging event for the same case.

Identify the value that selected the branch and compare the returned status with the API contract.

**Required capabilities**

Not specified yet.

### EX@LAB-06//EX-03

3. Check the status repair · 30 min

Draft exercise.
No implementation available.

Start the faulty revision with an open poll and Ana’s A.
Record the response to a switch to B, then restore the seed.

Patch the service branch and run the unit and regression checks.
Replay the valid switch, then pause a second request.

Show the status and stored choice before and after the patch.
Explain what the second request reveals about the caller and input.

**Required capabilities**

Not specified yet.

### EX@LAB-06//EX-04

4. Test a switch after closure · 35 min

Draft exercise.
No implementation available.

Use the supplied working revision with Ana’s A in a closed poll.
The test request changes A to B.

In a reset local copy, introduce a small defect that permits a vote after closure.
Choose a breakpoint and replay the switch.
Inspect the caller and open flag, then revert your change, reset and repeat.

Compare the two responses and stored choices.
Show whether the restored version rejected the switch without changing the vote.

**Required capabilities**

Not specified yet.

## Other requirements

- Expose the FastAPI handler, service branch and poll state for the same switch before and after closure.
  Supply staging events and resettable local tests so students can compare the HTTP status with the stored choice without implementing a client.
- Check · CHECK@QUIZ-06//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-06//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-06//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-06//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-06//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-06//EX-01 lacks a lab implementation.
- EX@LAB-06//EX-02 lacks a lab implementation.
- EX@LAB-06//EX-03 lacks a lab implementation.
- EX@LAB-06//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
