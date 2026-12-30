---
id: TASK-304.17
title: Retire superseded reports and update the authoring workflow
status: To Do
assignee: []
created_date: '2026-12-30T12:51:08Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.16
references:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/render
  - design/helpers/review.template.html
  - design/curriculum/reviews/README.md
  - design/README.md
  - lectures/lecture-07/README.md
  - assessment/practical-checks.md
  - TASK-126
  - TASK-192
  - TASK-221
documentation:
  - doc-25
parent_task_id: TASK-304
type: chore
ordinal: 198000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Old reports and hard-coded links will drift if two sets of outputs remain active. Finish the migration after the evidence comparison, preserving unique material and resolving references from the course, private consumers and open Backlog reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Resolve outstanding comparison findings before retiring design/coverage.md, plans/review.md and the superseded scope, weeks, prerequisites, progression, tools, topic-coverage and competencies HTML pages under design/curriculum/. Preserve unique guidance, historical context and each useful lookup at the destinations in doc-25.
- [ ] #2 Update incoming and outgoing links and fragments at their sources, including generated templates, Nickel records, root and design guides, Week 7 lecture and private assessment references. Where a pinned consumer cannot move together, preserve a working route and document its remaining owner.
- [ ] #3 design/AGENTS.md and design/helpers/README.md describe the new views directory, edit locations, current commands, dependencies, safe export and drift checks. Retire obsolete output paths, templates and tests once their useful coverage is preserved. Refresh stale references on open reviews through the Backlog CLI.
- [ ] #4 Regenerated outputs and tests pass from the documented checkout. Confirm no unintended stale destinations, and verify that policy, student revision, private source boundaries, existing weekly plan URLs and the standalone explorer still work.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
