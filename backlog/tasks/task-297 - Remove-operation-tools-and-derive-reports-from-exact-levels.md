---
id: TASK-297
title: Remove operation tools and derive reports from exact levels
status: To Do
assignee: []
created_date: '2026-12-29T22:28:47Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-295
  - TASK-296
references:
  - design/contracts.ncl
  - design/competencies/competency.ncl
  - design/helpers/plans.py
  - design/helpers/render/render_tools.py
  - design/helpers/course_coverage.py
  - design/operations.md
  - design/helpers/README.md
  - design/README.md
documentation:
  - doc-23
ordinal: 174000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once all teaching and assessment sources express the actual performances, keeping legacy selections or broad competency references would let authors reintroduce conflicting claims. Make the exact level the single source of tool information for operations and make differences from the previous reports reviewable.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Nickel and Python reject operation tools, even when empty, bare indicators and whole competency references in requires, introduces, practises and assesses. Preserve concepts, principles, valid empty relationships, actor rules and high-level planning references.
- [ ] #2 No indicator intrinsic or examples fields, local tool bindings, alternative selection logic or migration fallbacks remain. Reports derive each operation’s tools solely from the referenced levels, retaining actor, relationship, exact level, timing, source, scope and assistance where known.
- [ ] #3 Tests distinguish a reviewed empty list from unknown coverage, a multi-tool performance from alternatives, and a Basic prerequisite from Intermediate practice of the same tool. Summaries deduplicate without losing evidence or counting activity time or checks twice.
- [ ] #4 Compare the migrated schedule against the TASK-292 baseline at 9e303c3. Account for added and lost claims by operation and relationship, including conditional work and setup. Verify that provisioning alone gives no credit and private evidence stays private.
- [ ] #5 Author guides and examples agree with the enforced contracts. All plans, affected generated pages, tool and coverage reports, drift checks and relevant test suites pass with the pinned labs, lectures and assessment materials.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
