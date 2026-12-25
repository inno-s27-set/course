---
id: TASK-191.1
title: Define lifecycle roles, teaching locations and preparation rules
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T09:01:35Z'
updated_date: '2026-12-25T09:16:50Z'
labels:
  - curriculum
dependencies: []
references:
  - design/model.md
documentation:
  - doc-9
modified_files:
  - design/model.md
parent_task_id: TASK-191
ordinal: 120000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Existing roles conflate explanation and demonstration, and prior practice alone can obscure missing introductions.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The model maps existing roles to doc-9 and distinguishes first use from prior knowledge required
- [x] #2 Location and timing rules cover assigned readings, lab completion, quiz revision and assessment
- [x] #3 Performance expectations and advisory severity examples distinguish gaps from unknowns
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
1. Align the existing roles and exercise boundaries in design/model.md with doc-9.
2. Define evidence by location, chronology and separate introduction and preparation judgements with examples.
3. Review against doc-9 and check Markdown, links and diff scope.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed the existing Nickel roles against doc-9. Retained ambiguous introduce records as unspecified exposure so they cannot prove explanation. The supplied command example separates first use from required decisions. Location rules preserve exercise boundaries and assessment timing. Separate judgements and severity examples keep incomplete reviews from becoming confirmed gaps. Prettier, ESLint, new assessment link target and scoped git diff --check passed. Skipped renderers and code tests because the authored model is not a generator input and no code changed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Defined lifecycle roles, timing and performance evidence in design/model.md. Reviewed all three criteria against doc-9 and passed Markdown, link target and whitespace checks. The rules remain advisory. Schema changes, automated evaluation and weekly audits are separate tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
