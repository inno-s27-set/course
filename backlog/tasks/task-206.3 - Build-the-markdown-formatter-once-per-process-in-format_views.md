---
id: TASK-206.3
title: Build the markdown formatter once per process in format_views
status: To Do
assignee: []
created_date: '2026-12-25T21:12:26Z'
labels: []
dependencies: []
references:
  - design/helpers/format_views.py
parent_task_id: TASK-206
priority: medium
type: enhancement
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
format_pages in design/helpers/format_views.py:10 runs nix build --no-link --print-out-paths .#md-format on every call: ~1.9s of the ~2.8s per call (the treefmt run itself is the rest), even though the built package path cannot change within a process. Every renderer generate() goes through format_pages/format_page, and drift tests call generate() 3-4 times each (test_briefs.py test_determinism_and_drift 23s, test_tools.py test_drift 14s, and the single test_format_views.py test 2.8s for two tiny strings).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Repeated format_pages calls in one process run nix build at most once
- [ ] #2 Formatted output is byte-identical to current output for existing tests and drift checks
- [ ] #3 test_format_views and the drift tests pass unchanged
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
