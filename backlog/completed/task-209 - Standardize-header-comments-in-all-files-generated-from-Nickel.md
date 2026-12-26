---
id: TASK-209
title: Standardize header comments in all files generated from Nickel
status: Done
assignee:
  - '@codex'
created_date: '2026-12-26T07:05:28Z'
updated_date: '2026-12-26T07:14:00Z'
labels: []
dependencies: []
modified_files:
  - assessment
  - design/competencies/README.md
  - design/competencies/cmp/CMP-001.md
  - design/competencies/cmp/CMP-002.md
  - design/competencies/cmp/CMP-003.md
  - design/competencies/cmp/CMP-004.md
  - design/competencies/cmp/CMP-005.md
  - design/competencies/cmp/CMP-006.md
  - design/competencies/cmp/CMP-007.md
  - design/competencies/cmp/CMP-008.md
  - design/competencies/cmp/CMP-009.md
  - design/competencies/cmp/CMP-010.md
  - design/competencies/cmp/CMP-011.md
  - design/competencies/cmp/CMP-012.md
  - design/competencies/cmp/CMP-013.md
  - design/competencies/cmp/CMP-014.md
  - design/competencies/cmp/CMP-015.md
  - design/competencies/cmp/CMP-016.md
  - design/competencies/cmp/CMP-017.md
  - design/competencies/cmp/CMP-018.md
  - design/competencies/cmp/CMP-019.md
  - design/competencies/cmp/CMP-020.md
  - design/coverage.md
  - design/curriculum/competencies.html
  - design/curriculum/prerequisites.md
  - design/curriculum/scope.md
  - design/curriculum/tools.md
  - design/curriculum/topic-coverage.md
  - design/helpers/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-01/README.md
  - design/helpers/fixtures/lab-07/lab/exercises/exercise-03/README.md
  - design/helpers/plans.py
  - design/helpers/render_briefs.py
  - design/helpers/render_competencies.py
  - design/helpers/render_competency_records.py
  - design/helpers/render_coverage.py
  - design/helpers/render_lab_readmes.py
  - design/helpers/render_prerequisites.py
  - design/helpers/render_quizzes.py
  - design/helpers/render_readiness.py
  - design/helpers/render_registry.py
  - design/helpers/render_revision.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/tests/plans/test_views.py
  - design/helpers/tests/test_competency_records.py
  - design/helpers/tests/test_labs.py
  - design/labs/lifecycle.md
  - design/plans/README.md
  - design/plans/plan/PLAN-01/README.md
  - design/plans/plan/PLAN-01/brief.md
  - design/plans/plan/PLAN-02/README.md
  - design/plans/plan/PLAN-02/brief.md
  - design/plans/plan/PLAN-03/README.md
  - design/plans/plan/PLAN-03/brief.md
  - design/plans/plan/PLAN-04/README.md
  - design/plans/plan/PLAN-04/brief.md
  - design/plans/plan/PLAN-05/README.md
  - design/plans/plan/PLAN-05/brief.md
  - design/plans/plan/PLAN-06/README.md
  - design/plans/plan/PLAN-06/brief.md
  - design/plans/plan/PLAN-07/README.md
  - design/plans/plan/PLAN-07/brief.md
  - design/plans/plan/PLAN-08/README.md
  - design/plans/plan/PLAN-08/brief.md
  - design/plans/plan/PLAN-09/README.md
  - design/plans/plan/PLAN-09/brief.md
  - design/plans/plan/PLAN-10/README.md
  - design/plans/plan/PLAN-10/brief.md
  - design/plans/plan/PLAN-11/README.md
  - design/plans/plan/PLAN-11/brief.md
  - design/plans/review.md
  - design/registry.ncl
  - design/revision.md
  - labs
  - wiki/README.md
  - wiki/access.md
  - wiki/architecture.md
  - wiki/backend.md
  - wiki/browser.md
  - wiki/build.py
  - wiki/containers/storage.md
  - wiki/database.md
  - wiki/devshell.md
  - wiki/evidence.md
  - wiki/examples/README.md
  - wiki/examples/data_loss_after_redeployment.md
  - wiki/examples/meal_counts.md
  - wiki/examples/missing_minutes.md
  - wiki/examples/second_run.md
  - wiki/examples/shipping_fee.md
  - wiki/examples/stale_release.md
  - wiki/examples/unreachable_forecast.md
  - wiki/examples/wrong_file.md
  - wiki/examples/wrong_temperature.md
  - wiki/experiments.md
  - wiki/infrastructure.md
  - wiki/integration.md
  - wiki/investigation.md
  - wiki/networking.md
  - wiki/observability.md
  - wiki/patches.md
  - wiki/python.md
  - wiki/quality.md
  - wiki/registry.ncl
  - wiki/repairs.md
  - wiki/requirements.md
  - wiki/shell.md
  - wiki/ssh.md
  - wiki/test_build.py
  - wiki/testing.md
ordinal: 158000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Contributors can lose edits when a file is regenerated. Give them the source path and regeneration instructions where they first open the file. Use this Markdown example as the template.

```markdown
<!--
This file is generated. Do not edit it directly.
Edit design/competencies/cmp/CMP-002.ncl or its imports instead.
Regenerate with render_competency_records.py.
-->
```
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Every file generated from Nickel includes the agreed header using valid comment syntax for its format.
- [x] #2 Each header identifies the correct repository-relative Nickel source path or paths and the generator for that file.
- [x] #3 Checked-in outputs are regenerated and a second regeneration produces no further changes.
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
1. Inventory Nickel renderers and share the notice across Markdown, HTML and Nickel outputs.
2. Identify individual sources and aggregate inputs, preserving the authored competency guide and standalone wiki build.
3. Update tests, regenerate course and private checkout outputs twice, compare content and run drift checks and pytest.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Shared the formatter in wiki/build.py so the standalone wiki needs no course imports. Aggregate views use repository-relative patterns, while the editable competency guide warns only above its generated table. The scope covers Markdown, HTML and Nickel outputs. The ignored lecture JSON intermediate has no comment syntax and the lecture PDFs are built by Typst. The private assessment and labs checkouts contain regenerated pages. Three readiness hashes changed because they include competency Markdown.

Student staging validates the instructor README and writes only the student body, preserving the existing private-source boundary. All 19 pytest modules passed on rerun, including the release test. All renderer checks, validation of 11 plans and git diff --check in all three repositories passed. Compared hashes after two complete runs and repeated the lab comparison after the staging fix. No relevant checks skipped.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Standardized source and regeneration comments in 136 checked-in outputs across the course, labs and assessment. Verified identical repeated generation, renderer drift checks and 163 passing tests. The course pins the updated labs and assessment commits. Student lab releases omit private source notices.
<!-- SECTION:FINAL_SUMMARY:END -->
