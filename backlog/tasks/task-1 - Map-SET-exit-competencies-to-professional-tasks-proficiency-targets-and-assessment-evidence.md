---
id: TASK-1
title: >-
  Map SET exit competencies to professional tasks, proficiency targets and
  assessment evidence
status: Done
assignee:
  - '@codex'
created_date: '2026-12-17T10:58:05Z'
updated_date: '2026-12-20T08:56:37Z'
labels: []
dependencies: []
references:
  - design/README.md
  - design/swp-evidence.md
  - design/scope.toml
  - design/week7.toml
  - design/assessment.md
  - >-
    https://github.com/inno-s27-set/course/blob/efaf7c30972e194653a794e94bdbc510be7c3443/design/final.md
modified_files:
  - design/README.md
  - design/competencies.toml
  - design/competencies.html
  - design/render_competencies.py
  - design/review.html.in
  - design/test_competencies.py
ordinal: 1000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The weekly scope describes what students do, but instructors need a course-wide account of what students should be able to do by the end of SET and why. Week 7 illustrates the risk of overstating proficiency. Correct API output earns points even when nobody observes the student using a debugger. The model should support review as the teaching sequence changes. The 2026 SWP assignments are evidence for candidate tasks, with 2027 requirements still unconfirmed.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 A course-wide catalogue identifies intended exit competencies and links each to professional tasks with a rationale and source or explicit assumption.
- [x] #2 Each competency has observable outcomes with target cognitive level, autonomy, context, permitted help and resources, scope limits and success criteria.
- [x] #3 Reviewers can trace outcomes to prerequisites, scheduled practice and assessment criteria in both directions, with shared activities counted once.
- [x] #4 Coverage distinguishes practice, sampled observations and demonstrations required of every passing student, including evidence limitations and proposed versus agreed checks.
- [x] #5 A reproducible review shows the catalogue, weekly coverage and gaps in individual evidence. Week 7 demonstrates why passing API tests alone cannot establish debugger use.
- [x] #6 The authoring format and review workflow are documented, including how to detect broken references and prerequisite cycles.
- [x] #7 The generated read-only static site provides filters and linked views for the course-wide summary and detailed week 7 pilot.
- [x] #8 The review flags gaps between target proficiency and what current passing rules guarantee without changing grading rules.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Reuse scope and pilot records for scheduled practice and outcome criteria. Add sourced exit targets and evidence classifications in TOML.
2. Validate relationships and query coverage in SQLite. Generate linked, filterable static review and warnings.
3. Document regeneration and test integrity failures, navigation, time and pass claims against the rubric.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Agreed technical defaults for the pilot are Git-tracked TOML, a relational model queried with SQLite, automated integrity checks and curriculum warnings. Revisit Nickel after the pilot.

Mapped 11 session targets and five detailed pilot outcomes. Verified the 100-minute pilot, both directions of all links, invalid references, cycles and evidence classes. Exercised filters, search and cross-week navigation in headless Chrome.

### How the review is built

`design/render_competencies.py` joins `scope.toml` and `competencies.toml` by problem key so a change of week preserves the link to the professional task. For week 7, the ten activities in `week7.toml` replace the two summary investigations. Minutes belong to activities. For example, W7-04 and W7-05 share the same 15-minute deployment.

The generator reuses the scope validators, then builds an in-memory SQLite database. Prerequisites must appear before dependents, which catches cycles. Foreign keys and unique links catch missing endpoints and duplicate relationships. The offline page renders both directions from each stored link.

### Interpreting the warnings

The coverage query counts only agreed checks classified as required minima toward individual guarantees. Guided practical participation can satisfy a period requirement. It cannot establish independent performance at a specific checkpoint. For W7-03, follow `api-count`, `report` and `debug-demo` to distinguish correct output, completed entries and an optional observation of debugger use.

The generator labels current minima as partial. Instructors supply the reasons for each gap. If grading changes, review those judgments, the classification logic and the text in `design/review.html.in` against `assessment.md` and `final.md`.

### Reproducing the review

From the repository root, run `python3 -B design/render_competencies.py` and open `design/competencies.html` locally. Run the same command with `--check` to detect stale output and `python3 -B design/test_competencies.py` to verify links, timing, prerequisites and evidence classifications.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added a TOML and SQLite curriculum review with a generated offline catalogue, weekly views and evidence warnings. Current final minima only partially cover the workshop and defense targets. Full week 7 API credit leaves debugger use unobserved. Grading rules unchanged. Six regression tests, both generator drift checks and Chrome interaction checks passed. Revisit source assumptions when 2027 SWP requirements are confirmed.
<!-- SECTION:FINAL_SUMMARY:END -->

## Questions & answers

<!-- SECTION:QUESTIONS:BEGIN -->
### Q1

Asked 2026-12-17T10:58:15Z by @codex

> Which competencies must every passing student demonstrate individually, and which are intended learning targets with sampled or indirect evidence? Should the first review flag gaps under existing grading rules or also propose changes?

Answered 2026-12-17T11:19:50Z by @codex

> Separate intended proficiency from what every passing student must demonstrate. Flag gaps under current grading rules and leave grading changes for later review.

### Q2

Asked 2026-12-17T10:58:15Z by @codex

> Should the first review cover the whole course at summary level with week 7 in detail, or require equally detailed mappings for every week?

Answered 2026-12-17T11:19:51Z by @codex

> Summarize the entire course and map week 7 in full detail as the pilot.

### Q3

Asked 2026-12-17T10:58:16Z by @codex

> Are generated tables in Git sufficient for the first review, or do reviewers need a filterable site from the start?

Answered 2026-12-17T11:19:51Z by @codex

> Include a lightweight generated read-only site with filters and linked views from the first review.
<!-- SECTION:QUESTIONS:END -->
