---
id: TASK-111
title: Generate tool coverage and prerequisite warnings across weeks
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T15:35:55Z'
updated_date: '2026-12-22T08:01:23Z'
labels:
  - curriculum
dependencies:
  - TASK-109
references:
  - design/helpers/render_tools.py
documentation:
  - doc-3
modified_files:
  - design/README.md
  - design/tools/README.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/render_tools.py
  - design/helpers/test_tools.py
  - design/helpers/test_plans.py
  - design/curriculum/tools.md
ordinal: 72000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The tool report selects only the count pilot. Staff need to see where each interface is taught, assumed or checked and where the record is incomplete. See the matching section in doc-3 for implementation and validation.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 tools.md includes every week and links positive entries to their lecture, activity or check with guidance and assessment type.
- [x] #2 Staff infrastructure, mention, demonstration, practice, assumed use and tested use remain distinct. Unknown history never proves a first use.
- [x] #3 Tests cover missing choices, invalid mappings, recurrence across gaps, early assumptions, checks without prior practice and weekly introduction counts.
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
1. Traverse weekly schedules and resolve selections and check profiles per plan. Separate staff supplies from exposure.
2. Generate linked evidence, introduction counts, recurrence and prerequisite warnings with explicit unknowns.
3. Add mixed-week regression tests, update guides, regenerate and verify the design views.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept optional staff_tools separate from student history. Evidence follows plan order and uses local check profiles. Assumptions precede practice in the same step. Checks without checkpoints use only previous weeks because same-week ordering is unknown. Earlier gaps suppress introduction counts while preserving proven reuse.

Verified all 11 weekly rows and 103 links, including source lines. All 52 helper tests, scope, competency and tool drift checks, and git diff --check for design passed. Used nix develop for PyYAML. No design checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated weekly tool coverage, evidence links and prerequisite warnings. Mixed-week tests verify local IDs, guidance, gaps, introduction counts and checkpoint order. OpenObserve recurs in Weeks 4 and 7. Incomplete plans leave first exposures unconfirmed, three selections missing, four practical tool lists unknown and five assumptions with uncertain prior practice.
<!-- SECTION:FINAL_SUMMARY:END -->
