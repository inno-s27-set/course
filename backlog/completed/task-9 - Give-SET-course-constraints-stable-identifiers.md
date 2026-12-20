---
id: TASK-9
title: Give SET course constraints stable identifiers
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T07:02:47Z'
updated_date: '2026-12-20T07:03:32Z'
labels: []
dependencies: []
modified_files:
  - design/constraints.md
  - design/decisions/C001-staging.md
  - design/decisions/C002-investigation.md
ordinal: 9000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Course decisions need direct references to individual limits and assumptions in design/constraints.md.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each constraint has a unique CON-NNN ID and a linked index entry.
- [x] #2 Existing consequences, provisional assumptions and references remain available.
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
Keep the existing register path. Index ID-only headings, separate independent limits, link relevant decisions and verify coverage and anchors.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Short records fit one page and retain existing incoming links. ID-only headings keep anchors stable. Reviewed the original assumptions and consequences and split VM resources from deployment access. Verified 14 unique indexed records, original link coverage, local targets and anchors, and git diff --check -- design. No generated inputs changed. Repository-wide whitespace check flagged unrelated syllabus.md line 210.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Indexed SET CON-001 through CON-014 and linked two course decisions to specific records. All register and decision links passed validation. SET and Gym IDs are scoped independently.
<!-- SECTION:FINAL_SUMMARY:END -->
