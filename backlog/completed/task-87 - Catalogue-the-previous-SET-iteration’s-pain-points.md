---
id: TASK-87
title: Catalogue the previous SET iteration’s pain points
status: Done
assignee:
  - '@codex'
created_date: '2026-12-21T11:36:26Z'
updated_date: '2026-12-21T11:48:53Z'
labels: []
dependencies:
  - TASK-86
references:
  - external/main.md
modified_files:
  - design/pain-points/README.md
  - design/pain-points/pp/PP-001.md
  - design/pain-points/pp/PP-002.md
  - design/pain-points/pp/PP-003.md
  - design/pain-points/pp/PP-004.md
  - design/pain-points/pp/PP-005.md
  - design/pain-points/pp/PP-006.md
  - design/pain-points/pp/PP-007.md
  - design/pain-points/pp/PP-008.md
  - design/pain-points/pp/PP-009.md
  - design/pain-points/pp/PP-010.md
  - design/pain-points/pp/PP-011.md
  - design/pain-points/pp/PP-012.md
  - design/pain-points/pp/PP-013.md
  - design/pain-points/pp/PP-014.md
  - design/pain-points/pp/PP-015.md
  - design/pain-points/pp/PP-016.md
  - design/constraints/con/CON-004.md
  - design/constraints/con/CON-007.md
  - design/constraints/con/CON-010.md
  - design/constraints/con/CON-013.md
  - design/course-decisions/cdr/CDR-004.md
ordinal: 48000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The retrospective mixes past experiences, anticipated incidents and proposed solutions. Preserve the evidence and its limitations so future designers can reconsider the proposed fixes.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 All 18 source entries are accounted for, including distinct source mappings for the two PP-17 headings.
- [x] #2 Each historical PP records the context, observation, impact and source, marking missing evidence explicitly. Proposed solutions remain identifiable as proposals.
- [x] #3 Potential incidents without evidence of occurrence are identified for risk review. Relevant existing decisions and constraints are linked where justified.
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
1. Inventory the 18 entries under Pain points in external/main.md. Preserve the source ID, heading location and short topic in a mapping table. Distinguish PP-17 (WSL, line 559) from PP-17 (Nix downloads, line 567). Leave the source intact. Since external/ is currently untracked, include enough context for readers without that checkout.
2. Split each entry into reported observation, consequence, suspected cause, possible future event and proposed remedy where applicable. Mark unknown frequency, impact or provenance. Check whether PP-02 reports an actual deletion or a possibility and whether Nix rate limiting was observed. Route unsupported scenarios to TASK-89 with their original source identifiers. Check the historical scope of PP-03 and the SWP reports before generalizing them to SET.
3. Create one stable PP record per distinct supported observation using the TASK-86 guide. Include the affected people, iteration or context, evidence and limitations. For PP-01 preserve the report of excessive setup time and identify any inference about lost practice. Do not invent a duration or treat a suggested fix as adopted.
4. Review these candidate groupings against the current design. PP-01, 08, 09, 11 and WSL concern setup and usability. PP-02 and 03 concern agent safety and access. PP-04 through 07, 14 and 16 concern understanding, SWP preparation and retention. PP-10, 12, 13 and 15 concern participation, assessment quality, variants and grading workload. Preserve distinct observations even where the same change could help several.
5. Compare setup with CON-007, CON-010, CDR-004 and the lab lifecycle, agent access with CON-018, understanding with CON-004, and individual work with CON-013 and the assessment guides. Record justified links at the owning end defined in TASK-86. Flag unresolved coverage and obsolete proposals without declaring a past observation resolved.
6. Reconcile all 18 rows to a record, merged observation, risk candidate or documented exclusion. Check both duplicate headings, source traceability, index links and Markdown. Hand the failure candidates to TASK-88 and the uncertain events to TASK-89.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Verified all 18 source headings against the local notes, including WSL at 559 and Nix at 567. Split PP-12 because clarity and material coverage need separate checks. Kept SWP reports scoped to SWP and separated possible incidents and undated access claims from history. Linked relevant constraints and CDR-004 without asserting historical motivation or resolution. All 82 local links and anchors, ESLint, Prettier, scoped diff check, three renderer checks and 39 design tests passed. No generated changes or skipped design checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Indexed 16 reported difficulties from 15 source entries. The catalogue preserves proposals and evidence gaps, with failure candidates for TASK-88 and three entries for TASK-89 covering laptop file loss, agent access and Nix limits. The local source lacks event dates and prevalence. Source mapping, design tests and documentation checks passed.
<!-- SECTION:FINAL_SUMMARY:END -->
