---
id: TASK-67
title: Keep design model examples independent of teaching order
status: Done
assignee: []
created_date: '2026-12-21T05:20:10Z'
updated_date: '2026-12-21T05:20:19Z'
labels: []
dependencies: []
modified_files:
  - design/model.md
  - design/glossary.md
  - design/exercises/README.md
type: docs
ordinal: 28000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Moving a problem in the schedule can make numbered examples misleading even when their links still work. Duplicated timing and software support details can also drift from their source records.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Examples in design/model.md identify problems by name and remain accurate when teaching order changes.
- [x] #2 Activity durations and current software support status remain in the plans and software records.
- [x] #3 The glossary and exercise catalogue link to the persistence example, and all local links in the edited documents resolve.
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
Kept the worked examples and stable WEEK-NN directory links because schedule changes preserve problem identity. The persistence example now uses a hypothetical capability gap. Verified the plan and software records, all local links and heading anchors in the three edited documents, and git diff --check. All 15 week tests passed. No generated inputs changed, so regeneration was unnecessary.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Replaced scheduled week labels with problem names, removed duplicated timings and software status, and repaired both incoming persistence links. Link checks and 15 week tests passed. No outstanding follow-ups.
<!-- SECTION:FINAL_SUMMARY:END -->
