---
id: TASK-127
title: Define competency evidence when students know the fault
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T14:46:22Z'
updated_date: '2026-12-22T14:56:41Z'
labels:
  - curriculum
dependencies: []
references:
  - design/competencies/README.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-006.md
documentation:
  - doc-4
modified_files:
  - design/README.md
  - design/competencies/README.md
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-006.md
  - design/competencies/cmp/CMP-015.md
  - design/course-decisions/README.md
  - design/course-decisions/cdr/CDR-005.md
  - design/course-decisions/cdr/CDR-006.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/design-handoff.md
  - design/helpers/review.template.html
  - design/plans/review.md
  - design/threshold-of-success/tos/TOS-001.md
  - design/threshold-of-success/tos/TOS-002.md
ordinal: 88000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
All implementations and patches are available across labs and the exam. Current incident and independence guidance still relies on unfamiliarity.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The decision catalogue and successors or revisions to CDR-005 and CDR-006 preserve the rationale and remove incident secrecy as a condition.
- [x] #2 The competency framework and CMP-003 and CMP-015 separate observed reasoning and tracing from unaided discovery, authorship and locating a disclosed line.
- [x] #3 CMP-004 and CMP-006 specify evidence beyond recognizing an inverse or passing a known example, with a worked comparison.
- [x] #4 Course summaries, relevant success thresholds and generated competency views agree with the revised claims and pass the design checks.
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
1. Retain the original incident and release decisions as history and link to the current choices in the catalogue.
2. Align the competency records, worked comparison, summaries and success criteria with doc-4.
3. Regenerate all design views, review the changes and run drift checks and tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Revised CDR-005 and CDR-006 in place to preserve the dated rationale and existing links. Staff retain control of scope and one submission while students can read all patches. The competency records distinguish matched evidence and observed choices from discovery or authorship. A second Lecture Polls practice pair demonstrates why an inverse needs a discriminating input and verification. Aligned both proposed success goals without changing cutoffs. Regenerated all five design views and reviewed differences, including the Week 3 and 7 readiness hashes. All five drift checks, all 68 tests across six suites and git diff --check -- design passed. No design checks skipped. Pilot timing and marking agreement remain unverified.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Revised CDR-005 and CDR-006 and aligned competency claims, examples, success thresholds and generated views with visible patches. Independent review, five drift checks and 68 tests passed. Timing and marking agreement still require pilots.
<!-- SECTION:FINAL_SUMMARY:END -->
