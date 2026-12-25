---
id: TASK-193
title: Switch identifiers to reference format
status: Done
assignee: []
created_date: '2026-12-25T16:42:17Z'
updated_date: '2026-12-25T17:16:26Z'
labels:
  - curriculum
  - wiki
dependencies: []
ordinal: 139000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The reference format documented in design/helpers/README.md (TYPE@namespace//key, lone TOPIC:/EXAMPLE: segments, flat CMP/PLAN IDs unchanged) is not yet used by currently emitted identifiers. Migrate wiki catalogue IDs, generated lab/plan report IDs and operation references to it so prose, generated reviews and code agree on one identifier form. Operations gain local slugs (in the private labs submodule, pinned here) instead of positional references.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Wiki TOPIC, CONCEPT, PRIN, TOOL and EXAMPLE IDs use the reference format in wiki sources, catalog/build checks, registry and tests
- [x] #2 Generated exercise, activity, outcome and capability references use EX@, ACT@, OUT@ and CAP@ forms in helpers code, tests and generated reviews
- [x] #3 Every lab and lecture operation carries a unique local slug and is referenced as OP@LAB-NN//EX-NN//ACT:<activity>//<slug>
- [x] #4 No old-format composite identifier remains in authored or generated sources outside historical backlog records
- [x] #5 Full design validation from design/AGENTS.md passes and the labs pin matches the slug commit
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
1. Wiki IDs: catalog.ncl/build.py/tests and wiki/*.ncl literals to TOPIC:, CONCEPT@TOPIC://, PRIN@TOPIC://, TOOL@TOPIC://, EXAMPLE:; regenerate wiki and design registries.
2. Backbone helpers in plans.py (exercise/activity/capability/outcome/operation ref builders+parsers); switch plans.py, labs.py, course_coverage.py, render_registry/prerequisites/tools/briefs/scope/competencies/coverage/revision/readiness construction and parsing sites; contracts.ncl Item/Tool/OutcomeRef patterns.
3. Operation slugs: add required local id to Operation contract (Nickel+Python validation, unique per activity); author slugs for all lab (labs submodule), lecture and fixture operations; switch internal operation points from position to slug in course_coverage/renderers and curriculum/reviews PLAN-03/04/07; commit labs submodule and bump course pin.
4. Mechanical sweep of authored literals in docs/tests/template (helpers README, week-7, model, plans guides, labs README, reviews source strings) excluding historical backlog records; regenerate all design reviews.
5. Verify: wiki tests, all design helpers tests, full validation sequence in design/AGENTS.md, grep for old-format IDs outside backlog.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Lecture sessions use the analogue OP@PLAN-NN//ACT:<activity>//<slug> alongside key=<slug>, per user clarification that lectures and exercises both need key plus full identity; AC #3 names the lab form. Local IDs inside owning files stay local; qualified OP@/EX@/ACT@/OUT@/CAP@ forms are used where a namespace is carried. Position indices retained internally only for ordering.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Switched all emitted identifiers to reference format: TOPIC:/EXAMPLE: lone segments, CONCEPT/PRIN/TOOL@TOPIC:...//key, EX@/ACT@/OUT@/CAP@ for labs/plans, and OP@...//<slug> for every lab and lecture operation (labs submodule 04081e6 pinned). Central ref builders/parsers in design/helpers/plans.py; contracts and coverage accept slug or full OP@ id. Evidence: wiki build --check and 20 wiki tests pass; plans.py validates 11 plans; all 10 renderer --check pass; helper suites pass (course_coverage 12, prerequisites 8, labs 10, readiness 7, briefs 5, registry 10, competencies 15, tools 10, plans 38, exercises 14, format_views 1, competency_records 5, problems 4, workload 3); render_lab_readmes --check passes for labs/lab-01..10 and fixture; tracked-file grep for old TOPIC/CONCEPT/PRIN/TOOL/EXAMPLE/, LAB-NN/EX-NN and PLAN-NN/OUT-NN outside backlog/labs is clean. Historical backlog records excluded per scope.
<!-- SECTION:FINAL_SUMMARY:END -->
