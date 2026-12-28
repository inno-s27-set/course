---
id: TASK-271
title: Support explicit competency relationships on course operations
status: To Do
assignee: []
created_date: '2026-12-28T11:28:16Z'
updated_date: '2026-12-28T11:35:56Z'
labels: []
dependencies: []
references:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/curriculum/knowledge-index.ncl
documentation:
  - doc-19
ordinal: 166000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Authors currently need the operation role and context to interpret competencies. Make the relationship visible while existing lecture, lab and assessment sources still load. Keep knowledge actions, tool classifications and activity dependencies separate.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Activities use LearningOperation and checks use AssessmentOperation. The parent selects the contract without a separate kind field. Guidance remains independent of the relationship.
- [ ] #2 Nickel and Python reject conflicting references to the same level, mixed legacy and new target syntax, and relationships invalid for the operation context. Different levels of one indicator can coexist.
- [ ] #3 Equivalent legacy and explicit examples produce the same prerequisite, teaching, practice and assessment evidence, including assume and introduce roles.
- [ ] #4 Every operation in the new syntax explicitly declares requires. An empty list means no prerequisites. Nickel and Python reject omission. Author guidance distinguishes this from activity ordering.
- [ ] #5 LearningOperation records must have a nonempty introduces or practises list, or both for distinct targets. AssessmentOperation records must have a nonempty assesses list. Tests reject missing, empty-only and wrong-context targets.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
