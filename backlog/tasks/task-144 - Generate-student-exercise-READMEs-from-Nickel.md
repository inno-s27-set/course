---
id: TASK-144
title: Generate student exercise READMEs from Nickel
status: To Do
assignee: []
created_date: '2026-12-22T21:50:11Z'
labels:
  - curriculum
  - nickel
dependencies:
  - TASK-143
references:
  - labs/README.md
documentation:
  - doc-6
ordinal: 101000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Handwritten instructions can diverge from the specification and expose answers if instructor material is copied into a student release.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 A documented command renders each exercise README.md deterministically beside its spec and detects stale checked-in output.
- [ ] #2 Publication tests preserve student prompts, commands, evidence requests and working relative links while excluding private specs, answers, rubrics and instructor notes from student releases.
- [ ] #3 A student checkout can read the generated Markdown and run the lab without Nickel or the course registry.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
