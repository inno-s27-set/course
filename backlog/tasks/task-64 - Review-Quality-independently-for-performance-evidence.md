---
id: TASK-64
title: Review Quality independently for performance evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:12Z'
updated_date: '2026-12-20T23:42:07Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-63
references:
  - design/topics/quality.md
  - design/model.md
modified_files:
  - design/topics/quality.md
  - design/exercises/ex/EX-011.md
ordinal: 64000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-63. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/quality.md, the model and linked sources before comparing with the author’s conclusions. Adapt the measurement example to a documented Lecture Polls requirement or explicit proposal. Which workload, failures and timing boundary determine the claim?
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The review records the revision or files examined and independently answers the case and its changed condition, citing evidence and limits.
- [x] #2 Trace members through the exercise, capability evidence and generated coverage. Check shared activities, minutes, guidance and assessment claims against the plans and grading rules.
- [x] #3 Record independent design/AGENTS.md check results and a verdict. Cite locations for findings and verify corrections or link outstanding follow-up tasks.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Reconstruct the proposed run and changed timing boundary at ae464b2. Trace catalogue, plans and grading independently, compare with TASK-63, fix gaps and run all design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent review at ae464b2 agrees with the TASK-63 verdict. Pinned Lecture Polls QR-001 (f9eedfd) measures analysability. The closed poll A=5, B=5 latency target is proposed. After ten seconds of warm-up, ten sessions each start once a second for 100 seconds. Only correct HTTP 200 bodies received within 500 ms of client dispatch qualify. Six late, two HTTP errors, one wrong tally and two timeouts leave 989/1000 against 990 required. Omitting timeouts falsely passes. Handler timing excludes network and body delivery, so even perfect handler timings cannot establish client latency. Browser rendering stays outside both measurements.

Fixed design/topics/quality.md, Worked example. Simultaneous bursts and staggered starts had the same count. Specify staggered 100 ms starts independent of completions and compare actual sessions and times. Python assertions confirmed 100 starts per session, one second apart, 1000 total and both verdict calculations. Clarified EX-011 Constraints because a supplied report cannot show OP-008 execution. CAP-020 requires a complete schedule and validated outcomes. SW-001 lacks the endpoint and test, SW-002 has yet to verify pacing on the assigned VM and separate client (CON-011/012). No live run was possible.

Under design/model.md, unscheduled EX-011 adds no coverage. curriculum/topic-coverage.md shows CONCEPT-008 unknown across detailed weeks. OP-008 is shared with Testing. WEEK-07/plan.toml counts guided filter (12 min) and deploy (15 min) once each, requiring OP-008 for W7-02 and W7-05. Assessment remains unknown for execution. The practice claim and proposed quiz cannot prove execution, and assessment/assessment.md and grading.md give no such credit for API results, completeness or the exam. WEEK-09/plan.toml keeps 25 minutes for supplied report interpretation only. All three renderers and drift checks passed with unchanged outputs, as did competencies (8), tools (6), weeks (15) and git diff --check -- design.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after corrections to request spacing and the limits of report evidence. All design checks and 29 tests passed. The proposed run still requires a runnable build and rehearsal.
<!-- SECTION:FINAL_SUMMARY:END -->
