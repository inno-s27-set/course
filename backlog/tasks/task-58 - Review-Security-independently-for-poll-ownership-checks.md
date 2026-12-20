---
id: TASK-58
title: Review Security independently for poll ownership checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T23:19:03Z'
updated_date: '2026-12-20T23:35:58Z'
labels:
  - topics
  - goldfish
dependencies:
  - TASK-57
references:
  - design/topics/security.md
  - design/model.md
modified_files:
  - design/topics/security.md
ordinal: 58000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Goldfish review of TASK-57. Use a different agent in a fresh session without the author’s conversation. Reconstruct the case from design/topics/security.md, the model and linked sources before comparing with the author’s conclusions. Compare two teachers closing the same poll. How can students verify a rejected attempt leaves voting open?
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
Reconstruct the teacher comparison from the poll rules and evidence chain. Check scheduled HTTP practice and grading limits, clarify any missing control, then render and validate the design.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Independent review of f1c8b176a3b2 against design/model.md and CDR-002, Lecture Polls f9eedfd README and QR-001. In security.md lines 10–19 the two teacher sessions were checked, but Ana’s identity, initial saved A and ownership were assumed. A stale B could pass a readback. Revised the setup and checked the sequence against EX-008 and CAP-017/CAP-001. Verify Jo owns open poll 17, then expect authenticated Kim to be denied. Read open state afresh and confirm Ana can change A to B by retrieving B for Ana and 17. Jo closes the same poll successfully. Check closed state, refusal of A and unchanged B. An expired session tests authentication only. Preserve evidence of any unexpected closure and repeat with verified identities on the original fixture. SW-001 lacks both capabilities and SW-002 account isolation remains unverified. No live run is possible on the specification-only revision.

Security rows in curriculum/topic-coverage.md agree with plans. CONCEPT-006 is unknown throughout mapped weeks. OP-012 shares guided recover (15 minutes, W3-01, recovery-demo) and probe/retest (35 and 30 minutes, W4-02, route-demo). Count each activity once. Week 7 is unknown for both. Week 5 access spends 30 + 70 minutes on exercise access, with no EX-008 allocation. competencies.toml labels both demos Proposed/Sample. The supplied requests support guided evidence only under assessment/grading.md and practical performance is ungraded under assessment/assessment.md. Agree with TASK-57 on retaining the proposal. No new minutes or grading claims.

All three design renderers ran with no generated changes. All three --check runs, 8 competencies tests, 6 tools tests, 15 weeks tests and git diff --check for design passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Pass after correction. The example now checks all three identities, ownership and the original vote, records HTTP evidence and preserves unexpected closure evidence. Generated coverage stayed current and all 29 tests passed. Rehearsal awaits a runnable pilot and verified profile separation.
<!-- SECTION:FINAL_SUMMARY:END -->
