---
id: TASK-281
title: Generate private TA guides alongside student lab and exercise READMEs
status: To Do
assignee: []
created_date: '2026-12-28T21:15:35Z'
labels:
  - labs
  - nickel
dependencies:
  - TASK-280
references:
  - design/helpers/labs.py
documentation:
  - doc-20
ordinal: 176000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TAs need to follow the page a student sees while consulting private help and checkpoint answers. The private checkout should provide both views without requiring access to course reports.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Generate README.md and TA.md at lab and exercise level from shared sources. Preserve setup, deployment, recovery and navigation, with timings and checkpoint links in the TA overview.
- [ ] #2 Exercise pages place guidance before and troubleshooting after each operation. TA pages interleave labelled private callouts, expected results and the ordered checkpoint guidance from doc-20.
- [ ] #3 Both views end eligible exercises with an autochecker reminder derived from explicit eligibility. Checkpoint-only and ineligible exercises receive none.
- [ ] #4 Tests cover stale pages, drafts, relative links and release staging. Student previews and staged releases contain no private text, links or TA files at any depth.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 All acceptance criteria are verified and subtasks completed.
- [ ] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [ ] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [ ] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->
