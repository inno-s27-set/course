---
id: TASK-301
title: Migrate lecture, lab and checkpoint knowledge targets
status: To Do
assignee: []
created_date: '2026-12-30T09:56:34Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-299
references:
  - lectures
  - labs
  - design/helpers/fixtures/lab-07
  - design/curriculum/progression.md
  - design/curriculum/reviews/knowledge-pilot.md
  - design/operations.md
  - TASK-192
  - TASK-221
documentation:
  - doc-24
ordinal: 178000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture demonstrations, student attempts and checkpoint responses make different claims about the same material. At fb1299e three operation links have no classified knowledge action. The actual prompts and supplied help determine which claims the course can keep when the separate annotation disappears.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 All lecture and lab operations, checkpoint solution steps and maintained teaching fixtures use doc-24. Each introduction lists items as exposure. Each knowledge prerequisite, practice target and assessment target names its supported action. Operation-level knowledge annotations and separate relationship concepts and principles lists are gone.
- [ ] #2 Review the loopback claim in Lab 4 explain-destinations and the composite-key claims in Lab 7 join-accounts and group-filtered-choices against instructions and help. Record the evidence for each retained, revised or removed claim and preserve unresolved questions for review without defaulting to apply.
- [ ] #3 Lab 3 mount-demo keeps the prediction and explanation as distinct performances in one check. Week 7 distinguishes guided composite-key application and explanation, tally prediction, assumed application in diagnosis and the explanation sampled at the checkpoint.
- [ ] #4 Lecture and lab revisions pinned by the course agree with the migrated sources, fixtures, generated pages and reviews. Compare evidence with fb1299e by operation and relationship. Preserve student instructions, order, minutes, assistance, exact levels, derived tools and checkpoint sampling.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
