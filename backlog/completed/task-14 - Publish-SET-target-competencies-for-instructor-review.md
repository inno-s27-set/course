---
id: TASK-14
title: Publish SET target competencies for instructor review
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T08:10:07Z'
updated_date: '2026-12-20T08:11:51Z'
labels: []
dependencies: []
modified_files:
  - design/curriculum/competencies.md
  - design/README.md
  - design/assessment/exam.md
  - design/constraints.md
  - design/course-decisions/README.md
  - design/course-decisions/cdr/CDR-002.md
  - design/course-decisions/cdr/CDR-003.md
  - design/design-handoff.md
ordinal: 14000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Instructors need to review expected performance independently of the decision history and the earlier lab catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The curriculum defines CMP-001 through CMP-004 with stable links, shared conditions, evidence, dependencies and rationale.
- [x] #2 CDR-003 explains the choice and tradeoffs, and the design index and exam direct instructors to the authoritative targets.
- [x] #3 Links and generated review checks pass without changing the earlier catalogue.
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
Extract four targets into curriculum/competencies.md, refocus CDR-003 on the rationale, update references, then verify links and generated reviews.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept performance and evidence together in the instructor guide. CDR-003 explains how supplied patches leave time for comparison while limiting evidence of implementation ability. Both drift checks, six tests, 121 local links and git diff --check passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published CMP-001 through CMP-004 and linked the instructor guide from the design and assessment documents. Verified links, tests and generated reviews. The earlier catalogue remains unchanged pending TASK-15.
<!-- SECTION:FINAL_SUMMARY:END -->
