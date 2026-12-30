---
id: TASK-221
title: >-
  Map SET proficiency expectations to practice and individual assessment
  evidence
status: To Do
assignee: []
created_date: '2026-12-26T10:48:03Z'
updated_date: '2026-12-30T18:57:34Z'
labels:
  - curriculum
dependencies:
  - TASK-219
  - TASK-220
references:
  - design/plans
  - design/assessment/grading.md
  - TASK-298
  - design/curriculum/expectations.md
  - design/competencies/README.md
  - design/assessment/competency-evidence.md
  - design/views/tools.md
  - design/views/assessment.md
  - design/views/progression.md
documentation:
  - doc-10
ordinal: 142000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
A scheduled exercise can supply the very decision students are expected to make. Review the curriculum against actual practice and pilot evidence before treating proposed thresholds as supported. Reuse relevant findings from TASK-192 and share gaps with TASK-126.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Every active indicator has an entry assumption, minimum decision and target or an explicit pending judgment with a reason. Validation flags missing rows.
- [ ] #2 Each target links to suitable practice and each mandatory minimum to individual evidence, or the review identifies the gap and the decision or support involved.
- [ ] #3 Review proposed thresholds against the existing investigation, evaluation and independence judgments. Record conflicts and unresolved decisions without changing grading policy.
- [ ] #4 The generated overview and competency pages agree across the catalog and distinguish proposals from adopted expectations.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
TASK-298 individual evidence handoff. Compare design/curriculum/expectations.md and design/competencies/cmp with the sampled operations in design/plans, design/views/tools.md and design/assessment/competency-evidence.md. Entry, minimum and target remain pending for activate-shell, verify-runtime, capture-process, apply-and-reverse-patch, change-container, inspect-mount and join-records. Verify independent execution beyond guided Labs 1 and 3 and the runtime practice check. Look for preservation in both patch directions, live collection beyond supplied mount readings and per-key join counts beyond saved comparisons. TASK-298 records each evidence gap and untested substitution. No trial establishes a minimum or changes grading.

TASK-295 evidence review (labs 7286747, lectures b844a22). The ten new indicators have pending expectations. Week 2 samples explanations, not individual browser, Git, GitHub or Actions execution. Lab 4 samples checkout and running ID, direct route and event correlation by time/path/status with equivalent methods. Host identification does not test opening SSH. Seek a second independently verified host, fresh forward with changed port, local-edit preservation across checkout, named live route procedure and independently filtered event search before inferring wider proficiency. The laptop-only follow-up does not demand two competing predictions. See TASK-295 and design/curriculum/expectations.md.

TASK-296 at assessment 8151d81 distinguishes 15 proposed indicator samples, 18 knowledge samples and 12 review gaps. Check whether the alternatives require the intended reasoning. Use separate individual evidence for execution, evidence collection and unaided explanation. Consult the private assessment/operations.md review and quiz sources.
<!-- SECTION:NOTES:END -->
