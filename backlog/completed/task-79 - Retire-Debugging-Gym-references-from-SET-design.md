---
id: TASK-79
title: Retire Debugging Gym references from SET design
status: Done
assignee: []
created_date: '2026-12-21T08:45:26Z'
updated_date: '2026-12-21T08:46:24Z'
labels: []
dependencies: []
modified_files:
  - design/README.md
  - design/checks.md
  - design/course-decisions/cdr/CDR-002.md
  - design/curriculum/weeks.md
  - design/handoff.md
  - design/helpers/simulate_workload.py
  - design/studies/ta-workload/README.md
  - design/studies/ta-workload/historical/week-7.md
  - design/studies/ta-workload/historical/week-7.toml
  - syllabus.md
ordinal: 40000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The design index presents Debugging Gym as a remaining alternative and links to a product brief, but Lecture Polls is the selected pilot in CDR-002. Readers following design/ therefore encounter a retired alternative as if it were still a live option, including in the handoff and the historical workload study filename. Remove Debugging Gym as a live alternative from design documents while preserving the historical workload study content and the decision rationale in generic terms.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 design/delivery/gym-requirements.md is removed and design/README.md no longer presents Debugging Gym as an alternative
- [x] #2 No Debugging Gym, debug_gym, gym-requirements, or historical/debugging-gym references remain under design/
- [x] #3 Incoming links to the removed brief are fixed in CDR-002, design/handoff.md, and syllabus.md with no broken local links
- [x] #4 Historical workload study is preserved as historical/week-7.md/.toml and simulate_workload.py --historical reproduces the unchanged scenarios
- [x] #5 design/helpers/test_workload.py passes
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
1. Delete design/delivery/gym-requirements.md and remove the alternative mention from design/README.md and syllabus.md
2. Genericize remaining Debugging Gym mentions in CDR-002 and design/handoff.md so no links or live-plan statements remain
3. Rename historical workload study debugging-gym.md/.toml to week-7.md/.toml, update simulate_workload.py and all incoming links
4. Verify with grep, simulate_workload.py --historical, and test_workload.py
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Deleted design/delivery/gym-requirements.md and removed the alternative mention from design/README.md and syllabus.md. Genericized Debugging Gym mentions in CDR-002 (Alternative considered) and design/handoff.md (preserved decisions and Questions 142-143) to teaching application / the alternative, preserving rationale without naming the retired product. Renamed historical workload study debugging-gym.md/.toml to week-7.md/.toml with unchanged inputs; updated simulate_workload.py --historical help/path and all incoming links in checks.md, curriculum/weeks.md, handoff.md, and studies/ta-workload/README.md. Verified: grep under design/ finds no Debugging Gym/debug_gym/gym-requirements/historical-debugging-gym; local links in changed files resolve; simulate_workload.py --historical output matches historical table; renderer --check passes; test_competencies (8), test_tools (6), test_plans (17), test_workload (4) pass.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Retired Debugging Gym from SET design: deleted design/delivery/gym-requirements.md, removed its alternative mention from design/README.md and syllabus.md, genericized CDR-002 and handoff mentions to the alternative/teaching application, and renamed the historical workload study to historical/week-7.md/.toml with updated simulator path and links. Verified with design-wide grep (no matches), local-link check on changed files, simulate_workload.py --historical (unchanged scenario output), renderer --check, and test_workload/test_plans/test_tools/test_competencies passing. Limitation: completed Backlog records still mention the old gym-requirements path historically and were left untouched; changes are uncommitted in the working tree (syllabus.md also carries pre-existing local edits).
<!-- SECTION:FINAL_SUMMARY:END -->
