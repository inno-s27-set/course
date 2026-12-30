---
id: TASK-304.7
title: Compare course expectations with scheduled practice and checks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:55Z'
updated_date: '2026-12-30T17:58:54Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.1
  - TASK-304.2
references:
  - design/curriculum/expectations.md
  - design/curriculum/knowledge.ncl
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/helpers/render/progression.py
  - design/helpers/tests/test_progression.py
  - TASK-221
documentation:
  - doc-25
  - doc-10
  - doc-12
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render/progression_view.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_progression_view.py
  - design/views/progression.md
parent_task_id: TASK-304
type: enhancement
ordinal: 188000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A broad item match can hide whether the student practises the required action at the intended level and with the intended support. Show where the teaching sequence supports each target and where instructors need to review it. Keep judgments about proficiency thresholds with TASK-221.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/views/progression.md compares intended knowledge actions and exact indicator levels with their first and subsequent teaching, guided or independent practice and checks. Summaries lead to detailed weekly evidence and keep pending, excluded, proposed and agreed decisions distinct.
- [x] #2 Separate missing and additional practice, checks beyond expectations, unresolved mappings and missing checks. Preserve the difference between a missing direct match and a confirmed preparation gap. A planned check confers no attainment or grading change.
- [x] #3 Tests distinguish the Week 4 loopback recognition target from explanation practice and application requirements. Compare representative Week 3 and 7 cases and all direct occurrence totals with the existing progression analysis, including incomplete weeks.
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
1. Reuse the scheduled event stream, knowledge findings and indicator alignment in a separate scope-rendered instructor view.
2. Group exact performances by role and support with chronological weekly links. Keep incomplete evidence and unresolved levels visible.
3. Reconcile direct occurrences, pilot cases, decision states and links, then regenerate and check the scope outputs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The scope build shares CourseEvidence.scheduled and the existing knowledge_findings and alignment rules. Per-item timelines retain repeated operations and the weekly table counts target mappings, so a single prompt may supply multiple rows. Broad competency introductions keep the performance unknown. The old report stays available for reconciliation until TASK-304.17.

The initial comparison exposed a broad competency marked as exposure where the existing report shows an unknown performance. Corrected the label and reran the comparison. The progression, knowledge and plan view suites passed (38 tests and 387 subtests), including weekly totals, links and an empty week. Regeneration and render_scope.py --check passed. The full unrelated suite was not run.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added design/views/progression.md and editing guidance. All 338 direct occurrences reconcile by source, role, performance and relevant guidance across 11 weeks. Tests cover Weeks 3, 4 and 7 and distinguish unknown coverage from a direct match. TASK-221 retains individual evidence and proficiency decisions.
<!-- SECTION:FINAL_SUMMARY:END -->
