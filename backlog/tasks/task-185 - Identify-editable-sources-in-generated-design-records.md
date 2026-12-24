---
id: TASK-185
title: Identify editable sources in generated design records
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T22:25:47Z'
updated_date: '2026-12-24T22:26:05Z'
labels: []
dependencies: []
type: docs
ordinal: 113000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Contributors opening a generated design file can lose edits on regeneration. Weekly plans already show where to make changes, but other outputs give incomplete guidance.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Generated design records identify the renderer, editable sources and overwrite risk using the weekly plan convention.
- [x] #2 The competency index warning applies only to its generated table.
- [x] #3 Regeneration preserves the published content and all eight design drift checks pass.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Shared the weekly plan notice formatter across Markdown and HTML, with source-specific guidance for reviews. Used Nickel comments for the registry and limited the index warning to the generated table so contributors can still edit the surrounding prose. Compared regenerated bodies with HEAD after excluding comments and blank lines. All eight design drift checks and 129 helper tests passed. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Regenerated design records now identify their renderer and editable inputs and warn about overwritten edits. Published content is unchanged. All checks passed with no outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
