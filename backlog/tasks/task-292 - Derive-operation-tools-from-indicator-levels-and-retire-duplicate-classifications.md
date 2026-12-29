---
id: TASK-292
title: >-
  Derive operation tools from indicator levels and retire duplicate
  classifications
status: To Do
assignee: []
created_date: '2026-12-29T21:30:29Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-291
references:
  - design/curriculum/tool-procedures.md
  - design/helpers/tool_pilot.py
  - design/helpers/tests/test_tool_pilot.py
  - design/competencies/competency.ncl
  - design/contracts.ncl
  - design/operations.md
  - design/helpers/render/render_tools.py
  - design/curriculum/tools.md
  - TASK-192
  - TASK-221
documentation:
  - doc-22
  - doc-19
  - doc-17
ordinal: 169000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Use the catalogue decisions from TASK-291 to replace the separate classification of learning tools on operations. A student can interpret saved evidence without collecting it, and a tool needed to run a lab may require no prior proficiency. Authors need to express both facts without duplicating the learning targets.

TASK-290 left a transitional audit in design/curriculum/tool-procedures.md. The pilot reads its Markdown tables, rejects proposal keys once they enter the registry and expects the old targeted lists. Preserve the useful checks as the live model takes over. Review whether the document and pilot still serve a purpose after migration.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Approved indicators and their registered tool references are validated in the catalogue and registry. Operations derive learning claims only from exact levels in requires, introduces, practises and assesses, preserving distinct relationships and levels for the same tool.
- [ ] #2 Contracts and reports distinguish an intrinsic interface, a locally selected example, acceptable alternatives and supplied or saved evidence. Tests cover a psql or pgAdmin choice, saved rows, broad competencies and missing versus explicitly empty selections.
- [ ] #3 A separate environment inventory retains incidental clients, wrappers, setup and staff and student needs. Only definite selections count as required installations. Inventory use alone confers no learning credit.
- [ ] #4 Every current target, including the 60 pilot pairs, has a reviewed replacement, explicit reclassification or recorded gap. Compare reports by operation, scope and relationship and explain differences before retiring tools.targeted. Retire tools.supporting and redundant tools.details fields once their information has a verified home.
- [ ] #5 Updated sources, validators, documentation, tests and generated reports preserve local evidence and guidance, ordering and time budgets, supplementary evidence, check eligibility, sampling and private assessment boundaries. Existing grading policy remains unchanged.
- [ ] #6 Live checks cover the useful pilot cases without parsing proposal tables. Retire tool-procedures.md, tool_pilot.py and obsolete test or index references when superseded. Preserve unresolved decisions and useful evidence in maintained records and explain any remaining need for pilot material.
- [ ] #7 Hand the changed prerequisite and practice claims to TASK-192 for cross-week preparation review and the indicator expectations, checks and evidence gaps to TASK-221 for progression and individual assessment review.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
