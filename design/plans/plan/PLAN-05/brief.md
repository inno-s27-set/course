<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-05/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 5 · A teacher cannot close their own poll

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-05//EX-01

1. Start the local teacher session · 10 min

Draft exercise.
No implementation available.

Start the local app under the debugger.
Select the supplied owner account and open the practice poll.

Verify that voting is open and you can view local events in OpenObserve.
Keep the poll open and credentials private.

**Required capabilities**

Not specified yet.

### EX@LAB-05//EX-02

2. Trace a teacher session · 20 min

Draft exercise.
No implementation available.

Start the debugger on the supplied local revision with the owner signed in and the practice poll open.

Step through the guided local session check.
Inspect the page, request, session presence and response status.
Match the response ID to an OpenObserve event.

Use the API contract and event to explain whether the teacher was signed in.
Keep session credentials out of your notes.

**Required capabilities**

Not specified yet.

### EX@LAB-05//EX-03

3. Inspect the ownership check · 30 min

Draft exercise.
No implementation available.

Load a fresh open poll on the faulty revision and sign in as its owner.

Reproduce the owner’s failed close request through the API.
Locate the ownership comparison, inspect its inputs and apply the supplied fix.

Show which IDs were compared and explain how the comparison affected the response.

**Required capabilities**

Not specified yet.

### EX@LAB-05//EX-04

4. Check both teachers · 40 min

Draft exercise.
No implementation available.

Start the supplied corrected revision with an open poll and two teacher accounts.
Identify its owner.

Choose a breakpoint in the ownership check.
Replay as another teacher locally, inspect the caller and both IDs, then resume.
Check the poll state before attempting closure as its owner.
Run the authorization tests.

Compare the two responses and resulting poll states.
How does denial differ from a missing session?

**Required capabilities**

Not specified yet.

## Other requirements

- Expose session lookup and the ownership check in a local debugger.
  Supply owner and non-owner sessions, request IDs, matching events and a resettable open poll.
  Keep account provisioning outside the investigation.
- Check · CHECK@QUIZ-05//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-05//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-05//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-05//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-05//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-05//EX-01 lacks a lab implementation.
- EX@LAB-05//EX-02 lacks a lab implementation.
- EX@LAB-05//EX-03 lacks a lab implementation.
- EX@LAB-05//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
