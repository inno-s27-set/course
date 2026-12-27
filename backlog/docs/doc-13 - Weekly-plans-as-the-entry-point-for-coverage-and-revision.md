---
id: doc-13
title: Weekly plans as the entry point for coverage and revision
created_date: '2026-12-27T13:35:00Z'
labels:
  - curriculum
---
## One entry point per week

Start at `design/plans/plan/PLAN-NN/plan.ncl`. Follow its lecture and lab imports to the teaching materials, exercises and checks. A change to a scheduled activity should reach both the instructor coverage report and the student revision guide without a second edit to `design/curriculum/reviews/PLAN-NN.ncl`.

Today `design/helpers/course_coverage.py` combines scheduled events with a separate set of weekly files. Those files also contain evidence that the schedule cannot yet express. Simply deleting them can silently remove findings because the loader accepts missing reviews.

## Where authors make changes

| Fact | Authoritative source |
| --- | --- |
| Week, objectives, dependencies, scope and reading assignments | Weekly plan and its references to the assigned passages and deadlines |
| Lecture order, demonstrations and practice | `lectures/lecture-NN/session.ncl` and the relevant slide or activity |
| Lab order and timing | `labs/lab-NN/lab/lab.ncl` |
| Required knowledge, actions, support, prompts and checkpoint evidence | The operation, exercise or check that requires or provides them in the imported materials |
| Term definitions and identities | Wiki, exposed through the generated registry |
| Competency levels and course expectations | `design/competencies/cmp/*.ncl`, `design/curriculum/competencies.ncl` and `design/curriculum/knowledge.ncl` |
| Prerequisite relationships | Shared subject dependencies with the relevant catalogue item, SET-specific dependencies with the course expectation, local demands with the operation |
| Entry assumptions, diagnostics and review limits | Course assumptions in `design/assumptions/`, observations and limits with the evidence they qualify, and references from the plan where applicable |
| Grading rules and external evidence | `design/assessment/` and the relevant course-wide curriculum records |

Extend the owning contracts where needed. Keep instructor judgments private. Use stable references for matching and derive source paths and labels where possible. Prose can explain a decision without serving as its identifier.

## How the reports use the sources

Reuse the scheduled occurrences from TASK-244 and the existing plan traversal where they cover the same facts. Join weekly evidence to shared expectations by ID. Count each occurrence once within its evidence stream. Preserve the distinctions in doc-9 between planned and authored evidence, introduction and preparation, and direct and indirect demands. Keep the expectations described in doc-12 independent of observed practice.

For example, Week 1 lists Nix as demonstrated. Its review also describes students explaining how tool availability differs between shells. Those are different actions. Attach the explanation to the relevant lecture activity if supported. A draft prompt alone cannot establish that students practised independently or that an earlier explanation occurred.

Derive completeness only where the source establishes it. Preserve unknown timing, unresolved terms, scope limits and explicit reviewer judgments. A missing annotation cannot establish absence of teaching or completion of an audit.

## Retirement criteria

Account for all eleven weekly files. Compare findings, revision prompts and source links before and after migration. Explain intentional changes, including duplicate removal. Verify that changing one source updates both applicable reports and that incomplete inputs remain visible. Remove the weekly coverage files and their loader only after that comparison. Keep unrelated readiness reviews, research notes and historical Backlog records intact.
