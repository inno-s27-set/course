---
id: TASK-198
title: Make Lecture 7 BOPPPS with explicit per-slide Nickel tracking
status: Done
assignee: []
created_date: '2026-12-25T18:23:27Z'
updated_date: '2026-12-25T18:34:50Z'
labels: []
dependencies: []
references:
  - lectures/lecture-07/lecture.ncl
  - lectures/lecture-07/session.ncl
  - design/contracts.ncl
modified_files:
  - design/contracts.ncl
  - design/helpers/plans.py
  - design/helpers/test_plans.py
  - design/coverage.md
  - design/curriculum/prerequisites.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/review.md
  - design/revision.md
  - lectures/lecture-07/README.md
  - lectures/lecture-07/instructor.pdf
  - lectures/lecture-07/lecture.ncl
  - lectures/lecture-07/lecture.pdf
  - lectures/lecture-07/main.typ
  - lectures/lecture-07/session.ncl
ordinal: 144000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Lecture 7 already tracks concepts/principles at 11 of 18 slides in lecture.ncl coverage.teaching, but 7 slides have empty teaching, CMP-012 is introduced only at operation level, there is no explicit BOPPPS phase, objective, pre-assessment, distinct post-assessment, or summary slide. Restructure within the existing 90-minute activities, add the missing BOPPPS slides, tag every slide with its BOPPPS phase and registry teaching where it genuinely teaches an item, and validate/regenerate affected course artefacts.

Assumptions: keep the six existing activities and outcomes; add slides inside existing activities (no new activity IDs); BOPPPS capitalization Bridge/Objective/Pre-assessment/Participatory/Post-assessment/Summary.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every Lecture 7 slide declares a BOPPPS phase in Nickel (contracts.slide_coverage and exported contracts.slide) and plans.py accepts only the six phases
- [x] #2 Slides that previously had empty teaching and genuinely teach a registry item carry an explicit teaching link (at minimum CMP-012 on the stored-state inspection slides, CMP-019 on grouping, CMP-003 on diagnosing divergence); framing slides state their purpose via subject/method/boppps
- [x] #3 A distinct Objective slide, ungraded Pre-assessment slide, independent Post-assessment slide on an unseen changed case, and Summary slide exist and render in the deck
- [x] #4 nickel export of session.ncl and build.ncl succeeds, lecture PDFs rebuild, plans.py and relevant renderers/tests pass, generated outputs committed alongside inputs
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
1. Add optional boppps phase to contracts SlideCoverage/Slide; validate values in plans.py if present.
2. Tag all 18 existing Lecture 7 slides with a BOPPPS phase; fill empty teaching links where genuine (CMP-012 filter/join/refresh, CMP-019 aggregate, CMP-003 investigate) keeping roles consistent within each activity.
3. Add objectives + preassess slides to keys activity and postassess + summary slides to forecast-counts (transfer before postassess), redistribute minutes to keep 90 total, update prompts/results and README rehearsal slide numbers.
4. Show BOPPPS phase in instructor notes (and slide label if cheap), rebuild lecture.json/PDFs via build.sh.
5. Run nickel exports, plans.py, relevant renderers/tests; regenerate affected outputs and inspect diffs.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Implemented BOPPPS within the six existing activities (no new activity IDs, outcomes unchanged): added objectives (slide 2), preassess (3), postassess unseen switch-back case (21, worked alone; same reported 1/1 becomes correct, so verdict must follow shown case) and summary chain (22); redistributed minutes keys 15->12, identify 10->8, forecast-counts 15->20 (total still 90). Added optional boppps phase to contracts SlideCoverage/Slide (Choice of six phases) and plans.py validation; every slide declares a phase and an explicit teaching record ({} for framing/diagnostic slides). Filled genuine empty links: CMP-012 introduce on filter/join/refresh (aligns with existing rerun operation), CMP-019 introduce on aggregate/group, CMP-003 guided on investigate/forecast-counts; post-assessment independence recorded on its operation (practises test_oracle, role independent) because slide roles merge within an activity. Deck labels and instructor notes show the phase (main.typ). Updated existing stage assertion in test_plans.py. Regenerated scope/prerequisites/coverage/revision/readiness/tools outputs. Not committed; pre-existing unrelated changes (backlog/TODO.md, lab-vms, meetings submodules) untouched.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Lecture 7 is now BOPPPS (22 slides, still 90 min in the same six activities): Bridge opening, Objective slide, ungraded Pre-assessment predictions, Participatory slides 4-20, independent Post-assessment on an unseen voter-9 switch-back case, Summary chain for Lab 7. Nickel tracking is explicit per slide: contracts.slide_coverage/slide gained a boppps phase (validated to the six phases in plans.py), every slide declares subject/method/level/teaching/boppps, previously empty teaching was filled where genuine (CMP-012 on filter/join/refresh, CMP-019 on aggregate, CMP-003 on investigate; post-assessment independence on its operation). Deck/instructor PDFs rebuilt (22 projected pages, phases in labels/notes). Evidence: nickel exports of session/build OK; plans.py validates 11 plans; all renderer --check pass after regenerating scope/prerequisites/coverage/revision/readiness/tools; test_plans (38, incl. updated BOPPPS stage/slide assertions), test_registry, test_problems, test_readiness, test_briefs, test_workload, test_course_coverage, test_format_views, test_exercises, test_prerequisites, test_competencies, test_labs pass; Prettier and nickel format clean. Changes left uncommitted for review; unrelated pre-existing tree changes untouched. Follow-up: rehearse the tightened 12/8-minute opening activities live.
<!-- SECTION:FINAL_SUMMARY:END -->
