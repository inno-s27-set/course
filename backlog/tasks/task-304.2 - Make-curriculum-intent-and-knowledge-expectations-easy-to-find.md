---
id: TASK-304.2
title: Make curriculum intent and knowledge expectations easy to find
status: Done
assignee:
  - '@codex'
created_date: '2026-12-30T12:49:04Z'
updated_date: '2026-12-30T13:19:23Z'
labels:
  - design
  - curriculum
  - instructor-views
dependencies: []
references:
  - design/curriculum/overview.md
  - design/curriculum/weeks.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/knowledge.ncl
  - design/curriculum/expectations.md
  - design/model.md
  - design/helpers/tests/test_knowledge.py
documentation:
  - doc-25
  - doc-10
  - doc-12
  - doc-24
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/curriculum/README.md
  - design/curriculum/overview.md
  - design/curriculum/knowledge.md
  - design/curriculum/progression.md
  - design/helpers/README.md
  - design/helpers/render/progression.py
  - design/helpers/render/render_scope.py
  - design/helpers/tests/test_knowledge.py
  - design/model.md
parent_task_id: TASK-304
type: docs
ordinal: 183000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Teaching rationale, proposed outcomes and an older weekly narrative are mixed together. An instructor should be able to tell what SET intends to teach independently of which activities happen to be scheduled. Preserve unique design decisions while consolidating the curriculum.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/curriculum/README.md and overview.md explain the scope, teaching principles and sources of decisions. They lead to expectations, knowledge, practice examples, Software Project evidence, pilot notes and historical reviews with their status intact.
- [x] #2 Generated design/curriculum/knowledge.md links canonical terms to the independent recognize, recall, explain and apply decisions from knowledge.ncl. Proposed, adopted, pending or omitted and excluded decisions are distinguishable where supported.
- [x] #3 The curriculum separates intended proficiency from grading rules and scheduled opportunities. Changing a fixture activity leaves its authored expectations intact, and changing a knowledge decision updates the generated page and its drift check.
- [x] #4 Account for unique rationale, open decisions, Lab 0 and Week 7 guidance and timing assumptions in scope.md, scope-intro.template.md and weeks.md. Record the destination of material that belongs with delivery, schedules or workload before those pages are retired.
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
1. Map curriculum decisions and preserve teaching rationale and migration destinations in the curriculum index and overview.
2. Render independent actions and decision status for registry terms through render_scope.py and its drift check.
3. Test schedule independence and decision changes, regenerate and verify outputs and links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The curriculum guide maps decision owners and destinations for the older scope and weekly material. Keep those pages until TASK-304.17 verifies their replacements. The knowledge renderer uses course wiki membership for stable rows and only the authored fields of the shared Nickel index. This preserves omitted decisions even when a term has no scheduled uses. The existing scope build still requires the pinned private checkouts.

Verified all five decision states in fixtures. Changing an activity left the page identical and changing Apply to Recall changed only that target. Regenerated with render_scope.py, confirmed --check rejected a deliberately stale knowledge.md and passed after restoration. Checked 90 local links and anchors, git diff --check and uv run pytest (544 tests and 734 subtests passed). No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the curriculum guide, scope rationale and generated knowledge expectations for 25 course terms. Separated authored intent from opportunities and grading, and mapped Lab 0, Week 7, workload and pilot guidance to their destinations. All tests, link checks and scope drift checks passed. Legacy pages remain available pending the planned migration review.
<!-- SECTION:FINAL_SUMMARY:END -->
