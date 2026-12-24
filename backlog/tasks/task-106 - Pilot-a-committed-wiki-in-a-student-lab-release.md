---
id: TASK-106
title: Pilot a committed wiki in a student lab release
status: To Do
assignee: []
created_date: '2026-12-21T15:20:39Z'
updated_date: '2026-12-24T11:52:19Z'
labels:
  - wiki
dependencies:
  - TASK-104
  - TASK-164
references:
  - design/delivery/lab-lifecycle.md
  - design/delivery/reference.md
documentation:
  - doc-2
ordinal: 67000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need explanations before setup and without network access. Test navigation and reproducibility using the same full wiki in a private lab and its student export.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Record a novice trial of devShell navigation, return to the lab and SSH error lookup, including search time, lost positions and help requests.
- [ ] #2 The delivery guide and release checklist describe committed snapshots and keep exact commands, expected results and essential recovery in the lab.
- [ ] #3 A representative private lab and its student export contain identical ordinary wiki files at the lab root. Relative links work on GitHub and offline in a fresh clone before setup.
- [ ] #4 A subsequent refresh carries a correction into a new export while rebuilding the previous release still yields the original wiki.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
