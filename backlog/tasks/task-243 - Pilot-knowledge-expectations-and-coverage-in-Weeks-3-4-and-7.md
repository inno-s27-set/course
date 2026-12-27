---
id: TASK-243
title: Pilot knowledge expectations and coverage in Weeks 3, 4 and 7
status: Done
assignee:
  - '@codex'
created_date: '2026-12-27T10:21:31Z'
updated_date: '2026-12-27T12:06:49Z'
labels:
  - curriculum
dependencies:
  - TASK-242
references:
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/curriculum/reviews
documentation:
  - doc-12
  - doc-9
  - doc-10
modified_files:
  - design/README.md
  - design/coverage.md
  - design/curriculum/knowledge-contract.ncl
  - design/curriculum/knowledge.ncl
  - design/curriculum/prerequisites.md
  - design/curriculum/progression.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/render/progression.py
  - design/helpers/tests/plans/test_topics.py
  - design/helpers/tests/test_progression.py
  - design/model.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/review.md
  - design/revision.md
  - labs
  - lectures
  - design/curriculum/reviews/knowledge-pilot.md
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The proposed vocabulary needs testing against real operations before wider adoption. Storage, networking and database work each combine supplied steps with student reasoning. Use the pilot to identify where the classification is ambiguous and where the course team needs to reconsider its expectations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Pilot expectations and direct mappings cover the relevant concepts and principles in the three detailed weeks. Unresolved judgments are visible and each proposed expectation is distinguishable from a settled decision.
- [x] #2 Worked comparisons address changing the mounted volume, running a supplied loopback request versus explaining a failed connection, and predicting a tally versus selecting a row by composite key.
- [x] #3 The generated review traces representative matches and mismatches back to operations and prompts, separating guided practice, additional assessment demands and missing evidence. Verify the real cases without inventing mismatches.
- [x] #4 Record which expectations to retain, revise or leave open, any changes needed to the vocabulary and the recommendation for wider use. Cross-reference relevant findings for TASK-192 and TASK-221 without changing grading policy.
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
1. Inspect direct links, scheduled tasks and prompts against the four actions.
2. Label pilot proposals, map supported actions and document ambiguous cases and follow-ups.
3. Regenerate reviews, verify the real comparisons and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared all 12 directly linked pilot items against the scheduled plans. Eleven proposals use an explicit proposed flag. Total preservation stays pending. Kept unclassified procedures visible instead of inferring reasoning from execution. The pilot guide records retention and revision choices and the handoffs to TASK-192 and TASK-221. Local lab and lecture commits keep the pinned inputs reproducible without publishing them.

Verified all 12 pilot items have at least one classified occurrence. Of 70 direct occurrences, 41 have actions, including 8 check links. Documented seven ambiguous operation links. Updated two test fixtures to remove attached annotations when removing links. All 256 tests and 268 subtests passed on rerun. All 11 plans, 15 renderer drift checks, wiki, lab README checks, 12 pilot links and whitespace checks passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Piloted eleven proposed expectations and one pending decision across Weeks 3, 4 and 7. Regenerated reviews and tested real operations and prompts. Documented the additional mount prediction, guided network reasoning and limits of the supplied lookup. All checks passed. TASK-192 and TASK-221 can use the pilot findings to verify timing and individual evidence. Grading is unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
