---
id: TASK-68
title: Move contributor guidance and specialist examples out of the SET design model
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T05:24:35Z'
updated_date: '2026-12-21T05:26:02Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/README.md
  - design/glossary.md
modified_files:
  - design/README.md
  - design/model.md
  - design/glossary.md
  - design/operations/README.md
  - design/exercises/README.md
  - design/software/README.md
  - design/helpers/README.md
type: docs
ordinal: 29000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Readers following the opening SQL question through to assessment encounter migration details, catalogue editing instructions and two extended reviews along the way. Contributors need those details where they maintain records and interpret coverage.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The design index routes contributors to the right records. Topic migration guidance including OP-011, exercise roles and software gap review instructions live in the relevant guides without duplicating existing guidance.
- [x] #2 The persistence capability review and the multi-plan teaching coverage walkthrough remain accessible from the model in appropriate authored guides, with examples independent of teaching order.
- [x] #3 The model retains the changed-vote example, authoritative membership rule, exercise-to-outcome reasoning and the effect of missing capabilities on assessment evidence.
- [x] #4 The model explains why multiple topics do not multiply activity time and why a passing check alone cannot establish independent work.
- [x] #5 Incoming and outgoing links and heading anchors resolve, including references from the glossary, topic and exercise guides.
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
1. Merge author guidance into the design index and existing catalogue guides.
2. Put the capability case in the exercise guide and coverage examples alongside the review instructions. Retain general rules and links in the model.
3. Check local links, section anchors, preserved content and generated review drift.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Merged maintenance advice into existing guides to avoid a second set of authoring rules. The exercise guide owns the persistence review and the helpers guide owns the coverage walkthrough. Both use problem names and stable record IDs. Compared the changed-vote example, diagram and table against HEAD. All were unchanged. Checked 213 local links including 70 fragments across tracked Markdown and HTML touching the edited files, searched for obsolete anchors and passed git diff --check, three renderer drift checks and all three design test suites.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved contributor guidance and both specialist examples to their relevant guides. The model links to the examples and retains the reasoning about coverage, evidence and independent work. Link checks, renderer checks and design tests passed. TASK-69 remains separate.
<!-- SECTION:FINAL_SUMMARY:END -->
