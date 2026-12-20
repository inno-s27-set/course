---
id: TASK-41
title: Pilot granular teaching links with Containers and the Week 3 persistence plan
status: Done
assignee:
  - '@codex'
created_date: '2026-12-20T22:18:30Z'
updated_date: '2026-12-20T22:32:29Z'
labels: []
dependencies:
  - TASK-40
references:
  - design/topics/containers.md
  - design/weeks/WEEK-03/plan.toml
modified_files:
  - design/competencies/cmp/CMP-017.md
  - design/curriculum/competencies.toml
  - design/curriculum/topic-outcomes.md
  - design/helpers/README.md
  - design/helpers/render_competencies.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_weeks.py
  - design/model.md
  - design/topics/README.md
  - design/topics/containers.md
  - design/topics/integration.md
  - design/weeks/WEEK-03/README.md
  - design/weeks/WEEK-03/plan.toml
ordinal: 41000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The persistence plan links to all of Containers, which mixes several subjects with a timed recovery exercise. Test the revised model using the storage records and Week 7 conventions before broader migration.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Keep scope and the worked example in Containers. Move scheduled instructions into the plan and preserve unscheduled ideas as proposals.
- [x] #2 Record membership once. Link activities and outcomes to specific concepts, principles and operations, and checks to outcomes.
- [x] #3 The generated week distinguishes exposure, practice and demonstration and preserves timings and assessment commitments.
- [x] #4 Tests reject invalid references and cover Week 7 and plans without granular links.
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
1. Keep scope, membership and the worked case in Containers. Move recovery to the persistence plan and repair incoming links.
2. Extend the Week 7 conventions with optional item roles, outcome requirements and evidence subsets. Render Week 3 and classify proposed checks without changing grading.
3. Test references, budgets and compatibility, regenerate all reviews and verify links and drift.

4. Link member IDs and titles to their records and validate each Markdown link.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Containers owns the six member IDs. Week 3 uses per-item activity roles and limits demonstration links to the evidence subset of each referenced outcome. Reusing the Week 7 guide keeps the time checks and allows existing plans to omit granular links. The 35/50 minute split of the 85-minute investigation is a draft estimate. Both demonstrations are proposed samples. The HTML and tool reviews retain Week 7 as their detailed pilot.

Regenerated all three reviews and verified drift, 24 design tests, 233 local link occurrences and scoped git diff --check. The generated Week 3 README alone changed among the views. No required checks skipped. Classroom timings have not been trialled.

Linked all six members by ID and title. The parser checks each label and destination against the catalogue. All 24 tests, three drift checks, 239 local link occurrences and scoped whitespace checks passed.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Moved recovery into the persistence plan, retained the Containers example and proposals, and generated explicit exposure, practice, prerequisite and demonstration links. Existing budgets and grading are unchanged. All checks passed. Cross-week aggregation remains in TASK-42.

The Containers membership list now links directly to each catalogue record.
<!-- SECTION:FINAL_SUMMARY:END -->
