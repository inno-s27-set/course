---
id: TASK-130
title: Document task directories and independent patches for labs
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T15:43:28Z'
updated_date: '2026-12-22T15:48:54Z'
labels: []
dependencies: []
references:
  - labs/README.md
documentation:
  - doc-4
modified_files:
  - labs/README.md
  - design/delivery/lab-lifecycle.md
  - labs/lab-07
ordinal: 91000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lab authors need a consistent place for exercises and a way to preserve new functionality when repairing a change.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Course guidance covers numbered directories, optional changes and independent repair candidates.
- [x] #2 Lab 07 uses the layout and its student links resolve.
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
Document the agreed convention in labs/README.md, link it from the release guidance, move the three lab-07 exercises and verify Markdown links.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Numbered directories keep paths stable when titles change. Each task owns optional patches and may introduce behavior that a repair must retain. Lab 07 keeps its existing replays and now describes independent inputs. Checked 95 local links including anchors, compared all fenced task examples with HEAD and ran whitespace checks. No generated inputs or app logic changed, so no regeneration or app tests were needed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Documented the layout and migrated all three exercises in lab-07 commit 84ca869. Verified 95 local links and unchanged examples. The exercises retain their read-only replays.
<!-- SECTION:FINAL_SUMMARY:END -->
