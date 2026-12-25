---
id: TASK-173
title: Migrate topic guides for architecture, browser, backend and observability
status: Done
assignee:
  - '@codex'
created_date: '2026-12-24T16:33:54Z'
updated_date: '2026-12-24T18:32:55Z'
labels:
  - wiki
dependencies:
  - TASK-169
  - TASK-171
references:
  - design/topics/architecture.md
documentation:
  - doc-7
modified_files:
  - design/plans/architecture.md
  - design/plans/backend.md
  - design/plans/browser.md
  - design/plans/observability.md
  - wiki/backend.md
  - wiki/backend.ncl
  - wiki/browser.md
  - wiki/browser.ncl
  - wiki/examples/wrong_temperature.md
  - wiki/examples/wrong_temperature.ncl
  - wiki/observability.md
  - wiki/observability.ncl
  - design/README.md
  - design/competencies/cmp/CMP-015.md
  - design/competencies/cmp/CMP-015.ncl
  - design/competencies/cmp/CMP-019.md
  - design/competencies/cmp/CMP-019.ncl
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.template.md
  - design/curriculum/scope.md
  - design/curriculum/topic-outcomes.md
  - design/curriculum/week-7.md
  - design/curriculum/weeks.md
  - design/delivery/full-pilot.md
  - design/delivery/reference.md
  - design/handoff.md
  - design/model.md
  - design/plans/plan/PLAN-005/README.md
  - design/plans/plan/PLAN-005/plan.ncl
  - design/plans/plan/PLAN-006/README.md
  - design/plans/plan/PLAN-006/plan.ncl
  - design/plans/plan/PLAN-009/README.md
  - design/plans/plan/PLAN-009/plan.ncl
  - design/plans/review.md
  - design/problems/prob/PROB-003.md
  - design/registry.ncl
  - design/tools/README.md
  - design/tools/tool/TOOL-003.md
  - design/tools/tool/TOOL-003.ncl
  - design/tools/tool/TOOL-032.md
  - design/tools/tool/TOOL-032.ncl
  - design/topics/README.md
  - design/topics/quality.md
  - wiki/README.md
  - wiki/architecture.md
  - wiki/architecture.ncl
  - wiki/examples/README.md
  - wiki/registry.ncl
  - wiki/test_build.py
  - wiki/wiki.ncl
ordinal: 101000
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
1. Preserve four instructor cases and proposal status under design/plans, with links to the student topics and a shared investigation. Redirect incoming course links and retain old guides for TASK-175.
2. Extend architecture and add browser, backend and observability topics with inline illustrations and one fictional cross-topic investigation. The concept examples list has no entries specific to these four guides.
3. Regenerate public pages and course registry, check links and standalone export, run wiki and pinned course reviews, and record evidence for independent review.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Architecture, browser, backend and observability each map to the matching wiki article and design/plans file. One fictional greenhouse investigation connects diagram reading, response comparison, breakpoint inspection and request correlation. The private plans preserve the guided cases, checks and proposal status, with incoming design links redirected. No concept-examples.md entries belong specifically to these four guides. Original guides remain for TASK-175.

Wiki build and drift check, all 17 tests, standalone export and 881 local links in changed pages passed. Checked for private references and kept coverage unchanged. A clean local clone with labs pinned at 712b808 verified all generated reviews, including Week 7 readiness. The fictional dashboard was not run live.

All 120 design tests passed without skips in the pinned clone. The initial git archive could not verify submodule metadata, so the full suite and lab README checks were repeated with both repositories cloned locally. Validation log in /tmp/task173.u0rKoW/pinned.log.

Independent review compared all four guides with their plan copies and verified proposal status, course coverage, and reciprocal links in the standalone export. Improved the browser experiment by keeping both searches and changing response order. Made the debugger intervention a new replay. Rebuilt the wiki and repeated the 17 tests, export, 881 link checks and pinned registry, scope and readiness checks. GitHub rendering was not checked for these local edits.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Published four linked student topics and a shared fictional greenhouse investigation. Preserved instructor cases, checks and proposals in design/plans without changing teaching evidence. All 17 wiki tests, 120 pinned design tests, generated reviews, standalone export and 881 local links passed. The scenario is illustrative and local rendering was checked without a live dashboard or GitHub preview. TASK-175 retains responsibility for retiring the old guides.
<!-- SECTION:FINAL_SUMMARY:END -->
