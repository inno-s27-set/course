<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-09/plan.ncl or its imports instead.
Regenerate with render_briefs.py.
-->

# Week 9 · Poll results time out on staging

Instructor implementation brief · [Plan](plan.ncl) · [Instructor overview](README.md)

## Scheduled lab exercises

### EX@LAB-09//EX-01

1. Check the staging client · 10 min

Draft exercise.
No implementation available.

Point the supplied client at staging and select the closed poll.
Open the staging event stream in OpenObserve.

Check the target host, poll ID and event time range before sending the two measured requests.

**Required capabilities**

Not specified yet.

### EX@LAB-09//EX-02

2. Trace two requests · 25 min

Draft exercise.
No implementation available.

Use the supplied staging client, closed poll ID and event view with the success and timeout cases enabled.

Request results for the same closed poll twice.
Match the successful response to OpenObserve.
For the timeout, use the ID the client recorded before dispatch to search for events.

Record both request IDs and matching events.
What can you conclude if a request has no matching event?

**Required capabilities**

Not specified yet.

### EX@LAB-09//EX-03

3. Count failed requests · 40 min

Draft exercise.
No implementation available.

Use the supplied client trace and matching dashboard and event snapshots for the recorded closed-poll run.

Align the dashboard and log filters for the same interval and poll.
Group error records by request ID and compare them with failed client attempts.

Report the number of distinct failed requests and the number of error records.
Explain any difference.

**Required capabilities**

Not specified yet.

### EX@LAB-09//EX-04

4. Evaluate the results report · 25 min

Draft exercise.
No implementation available.

Set the supplied client interval to 100 ms and compare it with recorded dispatch times.
Identify where timing starts and ends, then evaluate the closed-poll report against the 99% target.

Show your denominator and how you handled timeouts and other failures.
State which workload your verdict covers.

**Required capabilities**

Not specified yet.

## Other requirements

- Serve a known closed poll under a repeatable workload.
  Record request IDs before dispatch and expose events, dashboard filters and dispatch times.
  Include timeouts in the report so students can evaluate the target without building a load generator.
- Check · CHECK@QUIZ-09//q1 — Use the printed alternatives.
- Check · CHECK@QUIZ-09//q2 — Use the printed alternatives.
- Check · CHECK@QUIZ-09//q3 — Use the printed alternatives.
- Check · CHECK@QUIZ-09//q4 — Use the printed alternatives.
- Check · CHECK@QUIZ-09//q5 — Use the printed alternatives.

## Gaps and verification

- Define activities for the scheduled exercises.
- Specify the lecture activities and their software needs.
- Identify the checks and their evidence.
- EX@LAB-09//EX-01 lacks a lab implementation.
- EX@LAB-09//EX-02 lacks a lab implementation.
- EX@LAB-09//EX-03 lacks a lab implementation.
- EX@LAB-09//EX-04 lacks a lab implementation.
- Capability support remains unverified in this brief.
  Check behavior on the pinned build.
