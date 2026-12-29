---
id: TASK-292
title: >-
  Derive operation tools from indicator levels and retire duplicate
  classifications
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T21:30:29Z'
updated_date: '2026-12-29T22:11:41Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-291
references:
  - design/competencies/competency.ncl
  - design/contracts.ncl
  - design/operations.md
  - design/helpers/render/render_tools.py
  - design/curriculum/tools.md
  - TASK-192
  - TASK-221
  - design/curriculum/tool-indicators.md
  - design/helpers/tests/test_tool_claims.py
  - design/helpers/plans.py
  - design/helpers/course_coverage.py
documentation:
  - doc-22
  - doc-19
  - doc-17
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use the catalogue decisions from TASK-291 to replace the separate classification of learning tools on operations. A student can interpret saved evidence without collecting it, and a tool needed to run a lab may require no prior proficiency. Authors need to express both facts without duplicating the learning targets.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Approved indicators and their registered tool references are validated in the catalogue and registry. Operations derive learning claims only from exact levels in requires, introduces, practises and assesses, preserving distinct relationships and levels for the same tool.
- [x] #2 Contracts and reports distinguish an intrinsic interface, a locally selected example, acceptable alternatives and supplied or saved evidence. Tests cover a psql or pgAdmin choice, saved rows, broad competencies and missing versus explicitly empty selections.
- [x] #3 A separate environment inventory retains incidental clients, wrappers, setup and staff and student needs. Only definite selections count as required installations. Inventory use alone confers no learning credit.
- [x] #4 Every current target, including the 60 pilot pairs, has a reviewed replacement, explicit reclassification or recorded gap. Compare reports by operation, scope and relationship and explain differences before retiring tools.targeted. Retire tools.supporting and redundant tools.details fields once their information has a verified home.
- [x] #5 Updated sources, validators, documentation, tests and generated reports preserve local evidence and guidance, ordering and time budgets, supplementary evidence, check eligibility, sampling and private assessment boundaries. Existing grading policy remains unchanged.
- [x] #6 Live checks cover the useful pilot cases without parsing proposal tables. Retire tool-procedures.md, tool_pilot.py and obsolete test or index references when superseded. Preserve unresolved decisions and useful evidence in maintained records and explain any remaining need for pilot material.
- [x] #7 Hand the changed prerequisite and practice claims to TASK-192 for cross-week preparation review and the indicator expectations, checks and evidence gaps to TASK-221 for progression and individual assessment review.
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
1. Snapshot the validated schedule, tool evidence and all 60 pilot pairs. Compare each operation with the TASK-291 decisions.
2. Register the seven indicators with pending expectations. Derive intrinsic interfaces from exact levels and bind local examples, alternatives or saved evidence to the relevant performance. Keep definite environment needs and local annotations separate.
3. Migrate labs, lectures, quizzes and fixtures together. Update validation, coverage and reports, compare scope and relationship changes, then retire the pilot.
4. Regenerate and test, record the migration review and hand off preparation and assessment gaps to TASK-192 and TASK-221.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Approved shared contract migration and private pushes. Compared the validated baseline at d131741 against 60 pairs across 52 operations, retaining source, scope, guidance, timing and prior learning references. See design/curriculum/tool-indicators.md#operation-review. Of these pairs 33 have an exact interface claim, five use supplied evidence, seven are incidental and 15 lack a justified level. The environment retains the runners for live checks. Seven catalogue entries have pending expectations. Removed the Markdown-driven pilot and handed preparation and individual review to TASK-192 and TASK-221.

The catalogue checks intrinsic tools and examples directly against wiki course tools so a stale generated ID index can be rebuilt. Tests cover invalid references, conflicting annotations, stale bindings, alternatives, saved rows, exact-level preparation and private quiz boundaries. Optional practical probes stay separate from definite needs. Unscheduled student and check inventories remain unknown. Updated fixtures that removed a level without removing its binding and expectations that gave wrapper or environment use learning credit.

Validated 11 plans and all 15 regenerated design reports with drift checks. Wiki, all ten lab page sets and the Lab 7 fixture passed. Checked 754 local links and staged whitespace. Ran pytest in groups with affected reruns, covering all 484 collected tests. The three plan fixture failures passed on rerun. The final 66-test rerun including the registry rebuild passed with 68 subtests. Rechecked all 60 migration rows against the baseline, including prior references, activity minutes and local annotations. No checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Exact indicator levels now determine tool learning claims. Environment needs, alternatives and saved evidence remain distinct. Replaced the Markdown pilot with live checks and preserved all 60 decisions in the operation review. Plans, generated pages, drift checks and tests passed. Grading is unchanged. TASK-192 and TASK-221 carry the preparation and individual evidence reviews, including 15 unresolved mappings and seven pending indicator expectations.
<!-- SECTION:FINAL_SUMMARY:END -->
