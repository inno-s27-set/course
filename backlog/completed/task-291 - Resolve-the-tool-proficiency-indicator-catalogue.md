---
id: TASK-291
title: Resolve the tool proficiency indicator catalogue
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T21:30:15Z'
updated_date: '2026-12-29T21:39:26Z'
labels:
  - design
  - curriculum
dependencies:
  - TASK-290
references:
  - design/curriculum/tool-procedures.md
  - design/competencies/README.md
  - design/competencies/cmp/prepare-change.ncl
  - design/competencies/cmp/run-known-revision.ncl
  - design/competencies/cmp/inspect-stored-state.ncl
documentation:
  - doc-22
  - doc-10
modified_files:
  - design/README.md
  - design/curriculum/tool-procedures.md
  - design/curriculum/tool-indicators.md
priority: high
ordinal: 168000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
TASK-290 reviewed 60 operation–tool pairs across 52 operations at 97a924e. Nine proposed indicators and three gaps remain outside the live catalogue. Decide which procedures deserve separate practice and evidence before changing the operation contracts. The pilot’s hypothetical Basic references illustrate how a report could work. They do not establish the level taught or assessed.

Review these options alongside the nine candidates.

- Lab 3 EX-04, `apply-mount-patch`. Consider broadening `prepare-change/reverse-patch` to `apply-and-reverse-patch`. Compare applicability, intended scope, preservation of other edits and the resulting diffs in each direction. Checking applicability alone cannot establish successful application or reversal.
- Lab 4 EX-03, `advance-checkout`. Consider `run-known-revision/update-checkout` for reaching the requested revision safely while preserving local work. A student may identify the current revision correctly yet lose edits during the update.
- Lecture 7 and Lab 7 EX-02, `join-accounts`. Consider `inspect-stored-state/join-records` for choosing keys and checking cardinality. A correct filter can still yield duplicated or missing records after a join.

The deliverable is a review ready for implementation. Leave live contracts, schedules and grading unchanged in this task.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each of the nine pilot candidates and three gaps has a documented decision to adopt, merge, reuse an indicator, defer or decline, with rationale and links to the relevant operations. The three suggested resolutions are evaluated explicitly.
- [x] #2 Each adoption identifies a distinct failure that existing indicators miss, inspectable student evidence, and a feasible guided example and changed case for repeated practice within the course budget. Record gaps where those conditions are unmet.
- [x] #3 Each accepted or revised indicator specifies its parent, key, action, Basic, Intermediate and Advanced performances and evidence, and whether a named interface is intrinsic, interchangeable or simply an example.
- [x] #4 The review reconciles affected pilot mappings with the decisions. Partial performances and unresolved levels retain their operation, evidence and intended relationship without gaining unsupported practice or assessment credit.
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
1. Compare all pilot candidates and gaps with existing indicators, scheduled operations and time budgets.
2. Write a review with decisions, level evidence, repeat practice and unresolved operation relationships. Preserve the executable pilot as a baseline.
3. Verify coverage, links and pilot checks, then summarize the handoff to TASK-292.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reviewed nine candidates and three gaps against the competency records and instructor schedules. Combined patch directions while retaining direction-specific evidence. Adopted join construction separately from comparison. Deferred host selection, forwarding, safe checkout updates and request capture because a guided or changed attempt is missing. Preserved pilot inputs and kept unresolved relationships outside the contracts.

Verified 21 level descriptions, links and coverage of 22 affected pilot pairs plus the Lab 7 comparison. tool_pilot.py verified 60 pairs across 52 operations and returned nine cases. All three test_tool_pilot.py tests and git diff --check passed. Skipped unrelated full suite and regeneration because only authored documentation changed. Proposed activity substitutions remain untimed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The catalogue review in design/curriculum/tool-indicators.md recommends seven indicators, including a merged patch procedure and a separate join procedure, and defers four. Links, pilot coverage and three focused tests passed. TASK-292 can use the operation handoff without importing hypothetical levels. Validate timing and evidence before assigning levels. No live contracts, schedules or grading changed.
<!-- SECTION:FINAL_SUMMARY:END -->
