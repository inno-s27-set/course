---
id: TASK-189
title: Keep generated wiki and design pages consistent with nix fmt
status: Done
assignee: []
created_date: '2026-12-25T05:41:04Z'
updated_date: '2026-12-25T05:41:24Z'
labels: []
dependencies: []
modified_files:
  - design/AGENTS.md
  - design/helpers/README.md
  - design/helpers/format_views.py
  - design/helpers/render_briefs.py
  - design/helpers/render_competencies.py
  - design/helpers/render_prerequisites.py
  - design/helpers/render_readiness.py
  - design/helpers/render_scope.py
  - design/helpers/render_tools.py
  - design/helpers/test_format_views.py
  - design/helpers/test_plans.py
  - wiki/CONTRIBUTING.md
  - wiki/access.ncl
  - wiki/architecture.ncl
  - wiki/backend.ncl
  - wiki/browser.ncl
  - wiki/build.py
  - wiki/containers/storage.ncl
  - wiki/database.ncl
  - wiki/devshell.ncl
  - wiki/examples/data_loss_after_redeployment.ncl
  - wiki/examples/meal_counts.ncl
  - wiki/examples/stale_release.ncl
  - wiki/examples/unreachable_forecast.ncl
  - wiki/examples/wrong_file.ncl
  - wiki/examples/wrong_temperature.ncl
  - wiki/infrastructure.ncl
  - wiki/integration.ncl
  - wiki/networking.ncl
  - wiki/observability.ncl
  - wiki/python.ncl
  - wiki/quality.ncl
  - wiki/shell.ncl
  - wiki/ssh.ncl
  - wiki/test_build.py
  - wiki/testing.ncl
ordinal: 117000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Regenerating the wiki and course reviews undid formatting applied by nix fmt. This produced noisy diffs and made freshness checks fail even when the course content was current.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Wiki and design Markdown reproduce the checked-in pages with one complete sentence per prose line.
- [x] #2 The design review generators and their checks use the same formatting as nix fmt, including the competency HTML review.
- [x] #3 Regression tests cover joining wrapped sentences, splitting prose and preserving fenced code.
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [x] #1 All acceptance criteria are verified and subtasks completed.
- [x] #2 Implementation notes briefly explain significant decisions, tradeoffs and rejected alternatives where relevant.
- [x] #3 Relevant checks pass, results and skipped checks are recorded, and affected documentation and generated files are current.
- [x] #4 Final summary states what changed and any remaining limitations or follow-ups.
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Reflowed wiki Nickel strings so the standalone builder preserves whole sentences. Design reviews combine sources and tables, so their generators now format temporary files with the pinned Nix package. This adds a Nix invocation but keeps checks read-only and avoids maintaining a second sentence splitter. Updated both author guides.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
The wiki and design generators reproduce the checked-in Markdown and competency HTML. All generator and lab README checks passed. nix fmt changed none of 190 files. All 20 wiki tests passed. Of 129 design tests, 128 passed on the full run and the remaining assertion passed on rerun after allowing formatted JavaScript. The new formatting regression test also passed. No generated pages needed changes.
<!-- SECTION:FINAL_SUMMARY:END -->
