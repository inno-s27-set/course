---
id: TASK-133
title: Resolve and validate exercise activities from weekly plan links
status: Done
assignee:
  - '@codex'
created_date: '2026-12-22T16:29:23Z'
updated_date: '2026-12-22T16:45:51Z'
labels:
  - curriculum
dependencies:
  - TASK-132
references:
  - design/helpers/plans.py
  - design/helpers/render_briefs.py
  - design/helpers/render_readiness.py
  - design/helpers/test_plans.py
documentation:
  - doc-5
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/plans.py
  - design/helpers/relationships.md
  - design/helpers/render_briefs.py
  - design/helpers/render_competencies.py
  - design/helpers/render_readiness.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_exercises.py
  - design/plans/README.md
ordinal: 94000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The plan helpers currently read activity definitions and software transitions from weekly sources. Moving activities into EX must preserve coverage, timing, assessment references and workload calculations during the pilot.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Plans can schedule EX references without inline copies of their activities or mandatory SV or CAP records. Existing unmigrated weeks still work during the pilot.
- [x] #2 Tests cover local activity references, prerequisites, cross-lab reuse errors, missing exercises, draft implementations, time budget mismatches and double counting.
- [x] #3 Plans, instructor briefs, readiness, competency, tool and workload reports derive consistent results from scheduled exercises. An unscheduled proposal adds no coverage and a requirement alone never counts as verified.
- [x] #4 Course checks work without private checkouts and distinguish unchecked links from verified ones. With a pinned lab available they detect missing exercise directories.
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
1. Resolve scheduled EX records into the common ordered activity and outcome lists before validation. Keep legacy weeks working during migration.
2. Adapt scope, brief, readiness, competency and tool views, including checkout-independent output and explicit directory diagnostics against the gitlink.
3. Exercise mixed plans, invalid schedules, absent and present pins, and common report/timing behavior in tests. Document syntax, regenerate and check all views.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Expand links once at load time so reports and workload calculations share ordered activities, qualified references and outcome IDs. Exercise requirements remain local, with checkout diagnostics on stderr so a private checkout cannot change generated pages. Inspect the staged gitlink tree, rejecting authored pins or forged qualified activity IDs. Keep inline schedules and weekly readers until migration.

Ran all five renderers and drift checks, all 74 design tests and scoped whitespace checks successfully. Synthetic Git fixtures cover absent checkouts, verified paths and untracked directories. Markdown lint reported 50 sentence-layout errors on unchanged lines in design/AGENTS.md and design/helpers/README.md and none on edited lines. No live rehearsal was attempted.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added exercise scheduling and validation across course reviews, including independent evidence and pinned-directory checks. All 74 tests and five drift checks passed. Earlier inline plans remain supported until migration. The Lab 07 pilot and rehearsal are separate tasks.
<!-- SECTION:FINAL_SUMMARY:END -->
