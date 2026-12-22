---
id: TASK-133
title: Resolve and validate exercise activities from weekly plan links
status: To Do
assignee: []
created_date: '2026-12-22T16:29:23Z'
updated_date: '2026-12-22T16:32:01Z'
labels:
  - curriculum
dependencies:
  - TASK-132
references:
  - design/helpers/plans.py
  - design/helpers/render_briefs.py
  - design/helpers/render_readiness.py
  - design/helpers/test_plans.py
documentation:
  - doc-5
ordinal: 94000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The plan helpers currently read activity definitions and software transitions from weekly sources. Moving activities into EX must preserve coverage, timing, assessment references and workload calculations during the pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Plans can schedule EX references without inline copies of their activities or mandatory SV or CAP records. Existing unmigrated weeks still work during the pilot.
- [ ] #2 Tests cover local activity references, prerequisites, cross-lab reuse errors, missing exercises, draft implementations, time budget mismatches and double counting.
- [ ] #3 Plans, instructor briefs, readiness, competency, tool and workload reports derive consistent results from scheduled exercises. An unscheduled proposal adds no coverage and a requirement alone never counts as verified.
- [ ] #4 Course checks work without private checkouts and distinguish unchecked links from verified ones. With a pinned lab available they detect missing exercise directories.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
