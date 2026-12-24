---
id: TASK-172
title: Migrate topic guides for containers, networking, database and integration
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:53Z'
updated_date: '2026-12-24T18:18:56Z'
labels:
  - wiki
dependencies:
  - TASK-169
  - TASK-171
references:
  - design/topics/containers.md
documentation:
  - doc-7
modified_files:
  - design/plans/containers.md
  - design/plans/database.md
  - design/plans/integration.md
  - design/plans/networking.md
  - wiki/examples/meal_counts.md
  - wiki/examples/meal_counts.ncl
  - wiki/examples/stale_release.md
  - wiki/examples/stale_release.ncl
  - wiki/examples/unreachable_forecast.md
  - wiki/examples/unreachable_forecast.ncl
  - wiki/integration.md
  - wiki/integration.ncl
  - design/README.md
  - design/assessment/assessment.md
  - design/competencies/cmp/CMP-016.md
  - design/competencies/cmp/CMP-016.ncl
  - design/course-decisions/cdr/CDR-001.md
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/topic-outcomes.md
  - design/curriculum/weeks.md
  - design/delivery/full-pilot.md
  - design/delivery/lab-lifecycle.md
  - design/delivery/reference.md
  - design/handoff.md
  - design/helpers/test_plans.py
  - design/model.md
  - design/plans/plan/PLAN-003/README.md
  - design/plans/plan/PLAN-003/plan.ncl
  - design/plans/plan/PLAN-004/README.md
  - design/plans/plan/PLAN-004/plan.ncl
  - design/plans/plan/PLAN-007/README.md
  - design/plans/plan/PLAN-007/plan.ncl
  - design/plans/review.md
  - design/problems/prob/PROB-003.md
  - design/registry.ncl
  - design/tools/README.md
  - design/tools/tool/TOOL-027.md
  - design/tools/tool/TOOL-027.ncl
  - design/tools/tool/TOOL-033.md
  - design/tools/tool/TOOL-033.ncl
  - design/topics/README.md
  - design/topics/browser.md
  - design/topics/concept-examples.md
  - design/topics/observability.md
  - design/topics/security.md
  - design/topics/testing.md
  - lectures/lecture-07/README.md
  - wiki/README.md
  - wiki/containers/storage.md
  - wiki/containers/storage.ncl
  - wiki/database.md
  - wiki/database.ncl
  - wiki/examples/README.md
  - wiki/networking.md
  - wiki/networking.ncl
  - wiki/registry.ncl
  - wiki/test_build.py
  - wiki/testing.md
  - wiki/wiki.ncl
ordinal: 100000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Students need the reusable explanations and reasoning currently mixed with instructor material in design/topics/. Include related entries from concept-examples.md and reuse shared investigations.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Each named guide has a documented destination for its engineering content, inline illustrations and worked investigations. Students can reach them through the wiki.
- [x] #2 Course scope, teaching notes, proposals and checks remain available in design or linked Backlog records with their status intact. Incoming links resolve.
- [x] #3 The standalone export has no private dependencies, instructor answers or unreleased exercise solutions. Wiki checks and affected course reviews pass.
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
1. Map the four guides and seven inline illustrations to wiki topics and instructor notes under design/plans. Retain proposal status and the existing guided cases in the notes.
2. Extend the three public topics, add integration and connect fictional investigations, reusing the greenhouse example. Redirect incoming links at source without removing legacy guides.
3. Regenerate the wiki and affected course reports with the pinned labs, test the standalone export, links, queries and coverage, then record evidence for review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Containers maps to wiki/containers/storage and the greenhouse investigation. Networking maps to wiki/networking and unreachable_forecast. Database maps to wiki/database and meal_counts. Integration maps to wiki/integration and stale_release. Seven related concept illustrations are covered inline. The four matching design/plans files preserve teaching scope, guided cases, checks and proposal status. Repointed incoming links and retained old guides for TASK-175. Independent review flagged overlap with a Week 4 solution. Replaced that case with a stale client proxy investigation and the reviewer confirmed the fix.

Passed 17 wiki tests, standalone export, build check, 1,331 local links and SQLite meal queries. All 120 design tests and renderer checks passed in an isolated checkout pinned to labs 712b808. Rechecked affected renderers after inline edits. Original 57 student anchors, term bindings and coverage report preserved. Fictional deployments were not run live.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Migrated four guides into student wiki articles and instructor plans. Three new investigations complement the existing storage example. Independent review and pinned checks passed. Old files remain pending TASK-175.
<!-- SECTION:FINAL_SUMMARY:END -->
