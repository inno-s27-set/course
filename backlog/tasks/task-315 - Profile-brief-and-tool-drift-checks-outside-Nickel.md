---
id: TASK-315
title: Profile brief and tool drift checks outside Nickel
status: To Do
assignee: []
created_date: '2026-12-30T16:26:01Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_tools.py
  - design/helpers/render/render_briefs.py
  - design/helpers/render/render_tools.py
  - design/helpers/format_views.py
documentation:
  - doc-27
type: spike
ordinal: 209000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Brief determinism and drift took 18.58 s including 8.34 s in Nickel. Tool drift took 9.77 s with no observed in-process Nickel calls. Repeated generation includes several stages whose costs are still unknown.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Measure loading, rendering, formatting and subprocess costs for each drift test, separating nested timings to avoid double counting.
- [ ] #2 Identify the largest repeatable cost and recommend a measured change or explain why further changes would compromise determinism, stale-file detection or check-mode file preservation.
- [ ] #3 Record commands, repeated timings and test outcomes in doc-27.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
