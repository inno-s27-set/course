---
id: TASK-60
title: Review Testing independently for vote-count test adequacy
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:06Z'
updated_date: '2026-12-20T23:37:50Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-59
references:
  - design/topics/testing.md
  - design/model.md
modified_files:
  - design/topics/testing.md
ordinal: 60000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-59. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/testing.md, the model and linked sources before comparing with the author’s conclusions. Why does a total-only test miss an ignored A-to-B change? Compare checking both choice counts.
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
Reconstruct the vote cases from the catalogue, trace plan and grading evidence, compare TASK-59, correct discrepancies and validate generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent review of c592a22. Lecture Polls README at f9eedfd specifies one latest choice per student. Recounted the worked example in Python. Both (1,1) and ignored (2,0) sum to two. Only the pair rejects the ignored switch. Both reject double counting (2,1), and both accept changing Ben instead of Ana (1,1). A lookup keyed by poll and voter distinguishes the latter.

In design/topics/testing.md under Worked example the third row and lookup implied work beyond EX-009. Clarified the four CAP-018 runs and the prediction-only row, matched each observation to its assertion, separated setup failures and skips, and made CAP-001 lookup an extension. SW-001 lacks both capabilities at the cited specification. SW-002 leaves local reset and execution unverified. No live run was possible.

Checked design/model.md and curriculum/topic-coverage.md against weeks/WEEK-07/plan.toml. EX-009 practises CONCEPT-007 and OP-008 but remains unscheduled. Concept coverage is unknown. OP-008 supports W7-02 and W7-05. Guided filter (12 min) and deploy (15 min, shared with W7-04) count once within 45 + 55 min. Review (8 min) reuses results. Week 8 reading adds no granular coverage. As TASK-59 concludes, claim practice and proposed quiz provide no execution evidence. Supplied cases leave independent CMP-006 adaptation untested under assessment/grading.md. Week 7 API 40/40/10 and report completeness 10 agree with assessment/assessment.md.

Verdict pass after corrections. Reviewed the corrected guide against CAP-018 and SW-001/002. All three renderers and drift checks passed with unchanged outputs. Competencies 8, tools 6 and weeks 15 passed. git diff --check passed for design.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after clarifying the four required runs, observations and optional identity check. All 29 tests and renderer checks passed. Lecture Polls has no executable fixture at the reviewed revision and local operation still needs rehearsal.
<!-- SECTION:FINAL_SUMMARY:END -->
