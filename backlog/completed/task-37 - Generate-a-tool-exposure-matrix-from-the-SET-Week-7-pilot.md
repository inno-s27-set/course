---
id: TASK-37
title: Generate a tool exposure matrix from the SET Week 7 pilot
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T18:10:48Z'
updated_date: '2026-12-20T18:14:16Z'
labels: []
dependencies: []
references:
  - design/pilots/week7/week7.toml
  - design/curriculum/scope.toml
  - design/tools/README.md
  - design/helpers/render_scope.py
modified_files:
  - design/AGENTS.md
  - design/README.md
  - design/helpers/README.md
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_tools.py
  - design/pilots/week7/week7.toml
  - design/tools/README.md
  - design/curriculum/tools.md
ordinal: 37000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Staff need to see which tools students encounter, use and answer questions about. Several tools can support the same operation, so catalogue links alone can overstate planned practice. Pilot the model on the count problem before extending it across the course. Keep the inventory independent of the schedule and defer minimum exposure requirements.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The pilot distinguishes lecture mentions, demonstrations, lab practice, quiz questions about a tool and individual practical assessment as independent categories.
- [x] #2 Coverage derives from structured teaching and assessment references. Lab practice follows selected operation tools, so the Week 7 join counts pgAdmin without counting psql.
- [x] #3 A generated matrix lists every registered tool by category with week references traceable to source records. Week numbers follow the schedule via stable problem keys.
- [x] #4 A weekly summary shows introductions, reuse and assessments where known. Both views distinguish missing information from reviewed absence and avoid claiming first use when earlier coverage is unknown.
- [x] #5 Contributor guidance explains recording exposure and regenerating the views. Automated checks cover invalid references, incorrect tool attribution and stale output, and existing design checks pass.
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
1. Review the count pilot and annotate tool-specific check evidence, leaving undocumented lecture coverage unknown.
2. Generate the matrix and weekly summary from the registry, schedule and structured pilot records. Preserve partial coverage and link evidence.
3. Document authoring, test attribution, missing data, ordering and drift, then run all design checks.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
The first and repeat repair rubrics explicitly require OpenObserve and pgAdmin evidence. The optional debugger observation and reasoning quiz impose no individual tool requirement. Four operations lack selected tools, so the lab evidence is partial. The pilot has no reviewed lecture or earlier-week history.

Reused the existing Quiz and Sample classifications and checked selected tools against operation links. Missing selections keep unconfirmed practice unknown. All three renderer drift checks, 14 tests, 39 generated links and design whitespace checks passed. No required checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Generated a five-category matrix for 31 tools and a weekly summary with activity and check evidence. Tests verify schedule changes, selected tools, partial records, invalid references and drift. Earlier weeks, lecture coverage and four operation selections remain unknown.
<!-- SECTION:FINAL_SUMMARY:END -->
