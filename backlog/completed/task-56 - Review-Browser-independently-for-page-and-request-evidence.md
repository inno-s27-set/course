---
id: TASK-56
title: Review Browser independently for page and request evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:01Z'
updated_date: '2026-12-20T23:33:57Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-55
references:
  - design/topics/browser.md
  - design/model.md
modified_files:
  - design/exercises/ex/EX-007.md
  - design/software/sw/SW-002.md
  - design/topics/browser.md
ordinal: 56000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-55. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/browser.md, the model and linked sources before comparing with the author’s conclusions. Compare visible counts with the vote request and response. What follows without debugging frontend code?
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
1. Reconstruct poll evidence and compare against the proposed exercise and capability. 2. Trace OP-006 in the plans, coverage and grading rules. 3. Correct discrepancies, run the design checks and record the review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent review of 8ef33dc14264. In design/topics/browser.md#worked-example, Ben stays on A and Ana requests B for poll 17. An acknowledgement naming B establishes what the service reported, while a status alone cannot. Expect 1/1. The fresh post-close 1/1 payload versus settled 2/0 page localizes the observed mismatch to delivery-to-display. If both show 2/0, the tally is already wrong in the response. Check current choices and aggregation (topics/database.md#worked-example). Neither trace establishes durable storage or a particular frontend fault. Made the two-voter/no-further-writes assumptions and the limit on inferring response use explicit.

OP-006 → proposed EX-007 → CAP-016. SW-001 lacks runnable pages and schemas. EX-007 omitted the student setup check required by exercises/README.md. Added and verified the link to SW-002#browser-investigation and an unverified two-session capture rehearsal. No live test is possible from the specification alone.

curriculum/topic-coverage.md lines 38–40 matches weeks/WEEK-07/plan.toml. Weeks 3/4 unknown. Guided inspect (10), trace (10 with OP-004/007), filter (12), deploy (15) and repeat (12) share 59 of 45+55 investigation minutes, counted once. Guided repeat-demo samples W7-04, matching assessment/assessment.md#verify-the-second-repair (refresh X at two and match a fourth stored attempt). No independent DevTools or vote check. Only API 40+40+10 and report completeness 10 earn points. grading.md requires separate live evidence of independence. Agree with TASK-55 on retaining the plan.

All design/AGENTS.md renderers and three drift checks passed with no generated changes. Competencies 8/8, tools 6/6 and weeks 15/15 passed. git diff --check -- design passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after corrections. Clarified browser evidence limits and linked EX-007 to a new student environment rehearsal. All design checks passed. CAP-016 remains missing in the pilot and unverified on student equipment.
<!-- SECTION:FINAL_SUMMARY:END -->
