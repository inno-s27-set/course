---
id: TASK-316
title: Reduce repeated formatting in brief and tool drift tests
status: To Do
assignee: []
created_date: '2026-12-30T19:20:26Z'
labels:
  - performance
  - testing
dependencies: []
references:
  - design/helpers/tests/test_briefs.py
  - design/helpers/tests/test_tools.py
documentation:
  - doc-28
  - doc-27
type: enhancement
ordinal: 203000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Brief and tool drift calls took 11.78 s and 5.67 s. The TASK-315 probe in doc-27 saved about 5.7 s across the two medians. It left the tests unchanged.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Identical inputs need at most two formatter launches for briefs and one for tools in the measured scenario, with two independent real brief writes.
- [ ] #2 Changed inputs and settings reach the real formatter. Both tests detect stale files and leave them untouched in check mode.
- [ ] #3 Report paired launch counts and median call times over three fresh runs per version in doc-28.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
