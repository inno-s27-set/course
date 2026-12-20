---
id: TASK-44
title: Pilot exercise, software and capability records with Week 3 and Lecture Polls
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:45:02Z'
updated_date: '2026-12-20T22:51:47Z'
labels: []
dependencies:
  - TASK-43
references:
  - design/model.md
  - design/weeks/WEEK-03/plan.toml
  - design/course-decisions/cdr/CDR-002.md
  - design/constraints.md
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/render_scope.py
  - design/helpers/test_weeks.py
  - design/model.md
  - design/weeks/WEEK-03/README.md
  - design/weeks/WEEK-03/plan.toml
  - design/exercises/README.md
  - design/exercises/capabilities.md
  - design/exercises/ex/EX-001.md
  - design/exercises/sw/SW-001.md
  - design/exercises/sw/SW-002.md
type: enhancement
ordinal: 44000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course authors need to determine whether Lecture Polls and the lab environment support the Week 3 persistence investigation. Use the model from TASK-43 to test how reusable records can expose gaps while keeping scheduling and support in the weekly plan. Limit the pilot to Week 3 and leave wider migration and product changes for separate work.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Exercise, software and reusable capability records have stable IDs and guidance on when to create each record and where to maintain each relationship.
- [x] #2 The persistence exercise links to applicable constraints and required capabilities and distinguishes prerequisite operations, concepts and principles from those students practise using existing catalogue IDs.
- [x] #3 Week 3 activities compare and repair reference the same exercise and remain traceable to W3-02 without duplicating time, support or teaching coverage.
- [x] #4 Software records distinguish Lecture Polls from its lab environment and identify which required capabilities each provides, citing evidence and flagging missing or unverified support.
- [x] #5 A reviewer can trace a capability gap, actual or hypothetical, to the affected exercise, activities and outcome and see what would need to change.
- [x] #6 Pilot references resolve, affected reviews are current and plans without exercise links remain valid.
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
1. Check the Week 3 plan and pinned software evidence against the existing model.
2. Add pilot Markdown records and author guidance, then link compare and repair through the weekly renderer.
3. Test reference integrity and optional links, regenerate reviews and verify the gap trace.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept capability definitions in one Markdown register with stable anchors and evidence on separate provider records. Used the existing catalogue checker for optional exercise links. Deriving outcomes through activities avoids a second schedule or coverage count. Treated a poll and voter as the proposed submission key because aggregate counts cannot establish continuity.

All three renderers and drift checks passed. Only the two Week 3 instructor rows changed in generated reviews. All 27 tests passed including optional, malformed and unknown exercise links and unchanged topic coverage. Verified 36 pilot links against local files and pinned Git objects, five capability assessments, both EX-001 activity paths to W3-02 and git diff --check for design. No runtime rehearsal because the pinned Lecture Polls specification has no runnable build.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added EX-001, five capability records and two software assessments. Both Week 3 activities link to the exercise and retain W3-02. Reviews and tests pass. A working vote lookup and local and staging rehearsals are still needed before delivery.
<!-- SECTION:FINAL_SUMMARY:END -->
