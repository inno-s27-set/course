---
id: TASK-31
title: Reassess SET topic guides for missing independent competencies
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T17:16:28Z'
updated_date: '2026-12-20T17:18:50Z'
labels: []
dependencies: []
modified_files:
  - design/competencies/README.md
  - design/curriculum/topic-outcomes.md
  - design/competencies/cmp/CMP-015.md
  - design/competencies/cmp/CMP-016.md
  - design/competencies/cmp/CMP-017.md
  - design/competencies/cmp/CMP-018.md
  - design/competencies/cmp/CMP-019.md
  - design/competencies/cmp/CMP-020.md
ordinal: 31000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The registry maps the existing independent actions, but the topic review may have overlooked decisions students need in Software Project.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Review every topic against the inclusion rules and justify changes in scope.
- [x] #2 Link new proposals to changed-case practice, observable evidence and assessment limits in the registry and topic review.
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
1. Compare the topic guides with the 14 records and SWP examples. 2. Document distinct decisions as proposed records and revise exercise boundaries and time tradeoffs. 3. Verify mappings, links, Markdown and renderer checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Compared all 11 guides to the inclusion rules. Separated navigation, CI interpretation, targeted recovery, credential handling, metric reconciliation and rule selection. Kept browser tracing, SQL consistency and test selection within existing targets. Proposed substitutions within the current budget. Verified 20 mappings, 178 local links and anchors, ESLint, competency formatting, diff whitespace, both renderer checks and six tests. No renderer inputs changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added six proposed records and aligned the topic review with practice and assessment limits. Documentation and renderer checks passed. Adoption and novice timing trials remain open. No passing rules changed.
<!-- SECTION:FINAL_SUMMARY:END -->
