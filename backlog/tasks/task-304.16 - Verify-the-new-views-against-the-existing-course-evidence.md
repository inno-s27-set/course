---
id: TASK-304.16
title: Verify the new views against the existing course evidence
status: To Do
assignee: []
created_date: '2026-12-30T12:51:07Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies:
  - TASK-304.15
references:
  - design/AGENTS.md
  - design/helpers/tests
  - design/curriculum/reviews/inventory.md
  - design/helpers/tests/test_revision_release.py
  - design/assessment/assessment.md
  - lectures/lecture-07/README.md
  - assessment/practical-checks.md
documentation:
  - doc-25
  - doc-9
  - doc-23
  - doc-24
parent_task_id: TASK-304
type: task
ordinal: 197000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Shortening a report can accidentally erase rare teaching links, change the meaning of a missing cell or expose private material through the embedded dataset. Compare the old and new views while both remain available, using identical pinned course inputs. Give the retirement task a reviewable record of what moved.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Record a before-and-after comparison for all eleven weeks with the course and pinned input revisions. Reconcile exact events and levels, topic membership, professional mappings, prerequisites, assumptions, guidance, tool use, minutes, unique checks, review states and unresolved findings. Explain each discrepancy and point to a replacement for each old lookup.
- [ ] #2 Walk through Week 3 storage, Week 4 loopback, Week 7 vote changes and tools, a partial week and the Week 10–11 assessment chain. Confirm Markdown and the offline UI agree within the scope of each rule, including unknowns and reviewed gaps.
- [ ] #3 Run scheduled-input validation, relevant Python and frontend tests, type checks, repeatable regeneration and drift checks. Verify file:// operation with the network disabled, keyboard navigation and source links. Check all generated public content, including the embedded payload, against private sentinel fixtures.
- [ ] #4 Record broken links or missing anchors in maintained Markdown, HTML, templates, Nickel strings, tests and pinned consumers. Each old heading and unique piece of guidance has a destination or documented disposition before removal. Keep private comparisons out of public outputs.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
