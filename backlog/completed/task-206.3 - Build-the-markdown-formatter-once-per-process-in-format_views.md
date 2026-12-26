---
id: TASK-206.3
title: Build the markdown formatter once per process in format_views
status: Done
assignee:
  - '@codex'
created_date: '2026-12-25T21:12:26Z'
updated_date: '2026-12-25T21:28:38Z'
labels: []
dependencies: []
references:
  - design/helpers/format_views.py
modified_files:
  - design/helpers/format_views.py
parent_task_id: TASK-206
priority: medium
type: enhancement
ordinal: 155000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
format_pages in design/helpers/format_views.py:10 runs nix build --no-link --print-out-paths .#md-format on every call: ~1.9s of the ~2.8s per call (the treefmt run itself is the rest), even though the built package path cannot change within a process. Every renderer generate() goes through format_pages/format_page, and drift tests call generate() 3-4 times each (test_briefs.py test_determinism_and_drift 23s, test_tools.py test_drift 14s, and the single test_format_views.py test 2.8s for two tiny strings).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Repeated format_pages calls in one process run nix build at most once
- [x] #2 Formatted output is byte-identical to current output for existing tests and drift checks
- [x] #3 test_format_views and the drift tests pass unchanged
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
1. Cache the md-format package path in format_views (module-level lazy singleton / functools.cache) so nix build runs at most once per process
2. Keep format_pages formatting behavior and error handling unchanged; cache failure behavior: do not cache failures silently wrong
3. Prove with counting wrapper: repeated format_pages/format_page calls run nix build once; output byte-identical
4. Run test_format_views and drift tests (briefs/tools), record timing
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Extracted the inline nix build into a private no-arg @functools.cache _formatter() (same pattern as plans.wiki_catalog) returning the md-format treefmt path; format_pages/format_page signatures unchanged and treefmt still runs per call (pages not cached). Root derives from __file__, fixed per process, so the no-arg key is correct.
Failure/threading: functools.cache does not cache exceptions, so a failed nix build raises CalledProcessError as before and the next call retries (verified: fail then success then cache hit = 2 attempts). No threading in design/helpers; worst case under a race is a duplicate idempotent build, so no lock added.
Evidence: counting script (monkeypatched check_output, 3x format_pages + 1x format_page): before 4 builds at 2.53-3.88s/call; after exactly 1 build, first call 2.409s, subsequent 0.71-0.77s, outputs byte-identical to test_format_views expectations. Coordinator re-run: 1 build, 2.861s first then 0.83-0.95s, PASS. Tests: test_format_views 1 passed; briefs/tools drift nodes 2 passed (16.68s combined); whole test_briefs+test_tools+test_format_views 16 passed, 3 subtests, 17.08s.
Limitation: per-process only; a new process re-runs nix build (store hit), and the cached store path is used for the process lifetime by design.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
format_views now builds the markdown formatter once per process via a cached _formatter() helper (~1.9s nix build removed from every call after the first: 2.4-2.9s first call, 0.7-0.95s subsequent), with failures not cached and formatted output byte-identical. test_format_views and the briefs/tools drift tests pass unchanged.
<!-- SECTION:FINAL_SUMMARY:END -->
