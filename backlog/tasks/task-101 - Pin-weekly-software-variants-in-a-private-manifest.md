---
id: TASK-101
title: Pin weekly software variants in a private manifest
status: To Do
assignee: []
created_date: '2026-12-21T13:04:12Z'
labels: []
dependencies:
  - TASK-100
references:
  - design/delivery/lab-lifecycle.md
  - design/software-variants/README.md
ordinal: 62000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Branch tips move while instructors prepare labs. A course commit must identify the tested software even before publication and after a subsequent correction.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 labs/base/variants.yaml on main maps each prepared SV-NNN to its matching lab-NN branch, full baseline SHA and full tested variant SHA.
- [ ] #2 Unpublished entries need no tag or destination. Published entries retain source and destination revisions for each correction and identify the inno-s27-set-lab-NN repository.
- [ ] #3 A check detects mismatched week IDs and missing revisions. A fresh checkout of an older course pin resolves both original variants after two branches advance.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
