---
id: TASK-135
title: Retire the shared capability catalog and weekly software variant records
status: To Do
assignee: []
created_date: '2026-12-22T16:29:50Z'
updated_date: '2026-12-22T16:32:03Z'
labels:
  - curriculum
dependencies:
  - TASK-134
references:
  - design/capabilities/README.md
  - design/software-variants/README.md
  - design/helpers/README.md
  - design/checks.md
documentation:
  - doc-5
ordinal: 96000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Once all plans use exercise interfaces, maintaining parallel CAP and SV records and legacy readers would leave competing sources for authors and reviewers.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Remove obsolete CAP and SV records, indexes and legacy parsing after checking that useful standalone material, pilot findings and evidence remain accessible.
- [ ] #2 Active authoring guidance, links, templates, generated reports and validation use exercise-local requirements and the relevant lecture or assessment sources. Historical records remain intact.
- [ ] #3 Regression tests, regeneration and link checks pass without the catalogs. No current plan requires a weekly software version or a globally registered capability.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
