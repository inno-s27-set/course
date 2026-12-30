---
id: TASK-290
title: Map tool procedures to competency indicators and pilot derived tool lists
status: Done
assignee:
  - '@codex'
created_date: '2026-12-29T21:01:25Z'
updated_date: '2026-12-29T21:18:35Z'
labels:
  - design
  - curriculum
dependencies: []
references:
  - design/operations.md
  - design/competencies/README.md
  - design/curriculum/tools.md
  - design/helpers/render/render_tools.py
documentation:
  - doc-22
  - doc-17
  - doc-19
  - doc-10
modified_files:
  - design/README.md
  - design/curriculum/tool-procedures.md
  - design/curriculum/tools.md
  - design/helpers/tool_pilot.py
  - design/helpers/tests/test_tool_pilot.py
ordinal: 167000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The tool report can credit practice with an interface even when students used a different procedure from the one later assumed. Authors also classify tools separately from the learning relationships. Use doc-22 to establish which procedures belong in competency indicators and how much of the tool inventory can be derived from operations. This first review and pilot should inform a course-wide migration without changing grading policy.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every currently targeted procedure in the scheduled activities and checks is accounted for by operation and tool, with an existing indicator, proposed indicator, incidental use or unresolved gap and a reason.
- [x] #2 Proposed indicators identify the parent competency, observable action, tool references and distinct Basic, Intermediate and Advanced performances with inspectable evidence. The review explains when an interface is only an example.
- [x] #3 A reproducible pilot derives tool lists from learning references for examples from Labs 1, 4 and 7 and covers all four relationships, including a demonstration and a check. It distinguishes supplied evidence from student tool use.
- [x] #4 Comparison with current reports explains changed or missing claims and shows that incidental use, whole competencies, alternative interfaces and unknown selections create no unsupported proficiency or prerequisite claims.
- [x] #5 The review recommends which operation tool fields can be retired and how to preserve any remaining inventory, guidance, timing and source information. It identifies follow-up work for catalogue and contract changes.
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
1. Enumerate targeted pairs from validated activities, checks and quiz records and compare evidence with catalogue indicators.
2. Write a curriculum review with proposed performances and a separate, reproducible pilot using exact references.
3. Verify coverage, conservative derivation and report differences without changing teaching or grading contracts.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Audited 60 targeted pairs in 52 scheduled operations, including practical checks. Existing indicators alone fit 31 pairs, proposed indicators alone fit 18, one uses both, seven are incidental and three remain gaps. Kept nine proposed indicators and hypothetical references outside the live contracts. The pilot compares renderer evidence against exact references and separate local examples so inventory cannot generate prerequisites. Regenerated 13 stale lecture line links in tools.md and verified no other report changes.

Verified the pilot output as nine JSON lines covering 11 current targeted entries across all four relationships. The full suite passed (481 tests and 579 subtests), as did render_tools.py --check, review formatting, links, anchors and git diff --check. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Mapped all 60 scheduled targets, proposed nine indicators and compared current and hypothetical references for Labs 1, 4 and 7 with the live renderer. The audit and full suite passed. Keep a separate run inventory. Catalogue and contract adoption, including review of forward patch application, checkout updates and account joins, remains follow-up work. No grading or schedule changes.
<!-- SECTION:FINAL_SUMMARY:END -->
