---
id: TASK-39
title: >-
  Introduce concept and principle records using container storage as a worked
  example
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:03:37Z'
updated_date: '2026-12-20T22:06:50Z'
labels: []
dependencies: []
modified_files:
  - design/concepts/README.md
  - design/concepts/concept/CONCEPT-001.md
  - design/concepts/concept/CONCEPT-002.md
  - design/concepts/concept/CONCEPT-003.md
  - design/principles/README.md
  - design/principles/prin/PRIN-001.md
  - design/principles/prin/PRIN-002.md
  - design/README.md
  - design/glossary.md
  - design/model.md
  - design/topics/README.md
  - design/topics/containers.md
ordinal: 39000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Topic prose leaves reusable knowledge implicit. Clarify what stays in a guide when extracting that knowledge.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each README explains inclusion and record contents.
- [x] #2 Containers connects a worked prediction to concepts, principles and an operation.
- [x] #3 Model, glossary and indexes agree and links resolve.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
Document the proposed record types and guide responsibilities, work through storage replacement in Containers, then check links and design tests.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept the investigation in the guide so readers can follow the repair without opening five records. Extracted reusable distinctions and conditional predictions. All 18 tests, three drift checks, 144 local links and git diff --check passed. No live Docker trial for this documentation change.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Documented guide and record responsibilities. The worked example covers container persistence and links three concepts and two principles. Design checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
