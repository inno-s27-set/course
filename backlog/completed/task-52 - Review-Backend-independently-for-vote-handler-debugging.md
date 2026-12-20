---
id: TASK-52
title: Review Backend independently for vote handler debugging
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:18:56Z'
updated_date: '2026-12-20T23:29:39Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-51
references:
  - design/topics/backend.md
  - design/model.md
modified_files:
  - design/model.md
  - design/topics/backend.md
ordinal: 52000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-51. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/backend.md, the model and linked sources before comparing with the author’s conclusions. Which breakpoint values distinguish a bad input from a rule defect when Ana switches choices? Check OP-010 assumptions.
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
Reconstruct the vote from the catalogue and design model, compare the source plans and grading rules with generated coverage, correct discrepancies and run the design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed bc33af2 independently. CDR-002 requires the latest choice in an open poll. For Ana in poll 17, B decoded and A/current plus B/requested in the rule with the handler on stack should yield B. A branch retaining A here implicates the rule. B decoded but A passed implicates the caller. A decoded requires comparing the captured choice (A upstream, B suggests decoding). In backend.md, moved the Ben assertion out of the return observation. Only a separate CAP-001 lookup can confirm both stored choices.

EX-005 practises OP-007 and OP-003 and assumes OP-010 for a justified patch and diff check. CAP-014 requires replay from the same seed. SW-001 lacks the executable rule and repair, SW-002 has no verified one-worker session. No live rehearsal or scheduling. Week 6 is a submission summary only. Compared WEEK-03/04/07 plans with curriculum/topic-coverage.md. OP-010 is assumed in repair (50 min), retest (30), filter (12) and deploy (15). W7-02 trace shares 10 minutes once across OP-006/004/007. Fixed model.md to reflect guided log search. W7-03 debug (12) and optional debug-demo guide OP-003. No independent source search or debugger evidence from API success, no extra graded checkpoint per assessment.md and grading.md.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after correcting the rule-exit evidence and guided search description. Reviewed both changes. All three design renderers and drift checks passed with no generated changes, as did 8 competency, 6 tool and 15 week tests and git diff --check for design. The proposed runtime still needs a working fixture and local rehearsal.
<!-- SECTION:FINAL_SUMMARY:END -->
