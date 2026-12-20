---
id: TASK-35
title: Extract Week 7 operations, tools and competency mappings
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T17:46:40Z'
updated_date: '2026-12-20T17:49:43Z'
labels: []
dependencies: []
references:
  - design/model.md
  - design/pilots/week7/week7.toml
  - design/curriculum/scope.toml
modified_files:
  - design/operations/op/OP-005.md
  - design/operations/op/OP-006.md
  - design/operations/op/OP-007.md
  - design/operations/op/OP-008.md
  - design/operations/op/OP-009.md
  - design/operations/op/OP-010.md
  - design/tools/tool/TOOL-005.md
  - design/tools/tool/TOOL-006.md
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/render_scope.py
  - design/helpers/test_competencies.py
  - design/model.md
  - design/operations/README.md
  - design/operations/op/OP-001.md
  - design/pilots/week7/week7.md
  - design/pilots/week7/week7.toml
  - design/tools/README.md
  - design/topics/README.md
  - design/topics/backend.md
  - design/topics/browser.md
  - design/topics/database.md
  - design/topics/integration.md
  - design/topics/testing.md
ordinal: 35000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The submission-counting pilot leaves readers to infer which operations and tools each activity uses and which competencies each outcome targets. This task covers the historical pilot. TASK-15 covers the wider generated competency catalogue.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 10 activities identify applicable OP IDs or explain why no reusable operation applies.
- [x] #2 Tools named in the pilot and weekly schedule link to the operations they enable without guessing unspecified products.
- [x] #3 Existing records are reused and new operations and tools meet catalogue rules and appear in their indexes.
- [x] #4 W7-01 through W7-05 link to relevant CMP IDs with reasons distinguishing guided practice from independent evidence.
- [x] #5 Mappings appear in the generated Week 7 review and both renderer drift checks and competency tests pass.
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
1. Compare the pilot and schedule with catalogue definitions and add missing reusable records and topic links.
2. Record activity operations, tool use and outcome targets in week7.toml and render them in the pilot review.
3. Test reference validation, regenerate both reviews and check drift, links and evidence limits.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The pilot links eight activities to nine operations and explains why predict and review reuse earlier observations. Six new proposed operations and two tools supplement the existing records. Four named tools have reciprocal links. Test, patch, search and deployment products remain unspecified. The five outcome rationales describe practice and evidence limits without changing grading or the wider TASK-15 catalogue.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated the Week 7 activity, tool and competency mappings with linked catalogue titles. Verified all ten activities and five outcomes, catalogue indexes and 208 local link destinations. Both renderer drift checks, eight tests and git diff --check passed. The mappings describe the historical pilot only.
<!-- SECTION:FINAL_SUMMARY:END -->
