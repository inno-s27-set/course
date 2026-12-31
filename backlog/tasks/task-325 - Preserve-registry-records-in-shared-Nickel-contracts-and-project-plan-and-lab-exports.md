---
id: TASK-325
title: >-
  Preserve registry records in shared Nickel contracts and project plan and lab
  exports
status: To Do
assignee: []
created_date: '2026-12-31T14:17:15Z'
labels:
  - nickel
dependencies: []
references:
  - design/catalog-contracts.ncl
documentation:
  - doc-30
ordinal: 160000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Reference currently strips metadata during validation. CourseTool then searches for the same tool again. Plans and labs already author records and their consumers expect compact exports.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Shared item, tool and level relationships retain canonical records through validation and reject invalid kinds, unknown IDs and duplicates by identity where uniqueness is required.
- [ ] #2 Competency tools retain metadata and enforce canonical course membership even with a forged flag. Registry regeneration works with a stale ID index.
- [ ] #3 Tests compare plan and lab exports and coverage against existing results. The helpers guide documents the working contract and export boundary.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
