---
id: TASK-2
title: Group design files by purpose and simplify navigation
status: Done
assignee:
  - '@codex'
created_date: '2026-12-17T11:35:08Z'
updated_date: '2026-12-17T11:38:53Z'
labels: []
dependencies: []
references:
  - design/README.md
modified_files:
  - design/assessment/assessment.md
  - design/assessment/final.md
  - design/curriculum/competencies.html
  - design/curriculum/competencies.toml
  - design/curriculum/overview.md
  - design/curriculum/scope-intro.md
  - design/curriculum/scope.md
  - design/curriculum/scope.toml
  - design/curriculum/swp-evidence.md
  - design/curriculum/weeks.md
  - design/delivery/collaboration.md
  - design/delivery/gym-requirements.md
  - design/delivery/lab-lifecycle.md
  - design/delivery/reference.md
  - design/pilots/week7/simulate_week7.py
  - design/pilots/week7/week7-workload.md
  - design/pilots/week7/week7.md
  - design/pilots/week7/week7.toml
  - design/tools/README.md
  - design/tools/render_competencies.py
  - design/tools/render_scope.py
  - design/tools/review.html.in
  - design/tools/test_competencies.py
  - design/topics/architecture.md
  - design/topics/backend.md
  - design/topics/browser.md
  - design/topics/containers.md
  - design/topics/database.md
  - design/topics/integration.md
  - design/topics/networking.md
  - design/topics/observability.md
  - design/topics/quality.md
  - design/topics/security.md
  - design/topics/testing.md
  - design/README.md
  - design/architecture.md
  - design/assessment.md
  - design/backend.md
  - design/browser.md
  - design/collaboration.md
  - design/competencies.html
  - design/competencies.toml
  - design/containers.md
  - design/database.md
  - design/decisions/C001-staging.md
  - design/decisions/P001-sessions.md
  - design/final.md
  - design/gym-requirements.md
  - design/handoff.md
  - design/integration.md
  - design/lab-lifecycle.md
  - design/networking.md
  - design/observability.md
  - design/quality.md
  - design/reference.md
  - design/render_competencies.py
  - design/render_scope.py
  - design/review.html.in
  - design/scope-intro.md
  - design/scope.md
  - design/scope.toml
  - design/security.md
  - design/simulate_week7.py
  - design/swp-evidence.md
  - design/test_competencies.py
  - design/testing.md
  - design/week7-workload.md
  - design/week7.md
  - design/week7.toml
  - design/weeks.md
type: chore
ordinal: 2000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The flat design directory mixes teaching topics, course policy, pilot materials and tooling. Instructors need an obvious starting point, and contributors need to find the inputs behind generated reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 Keep README.md and handoff.md at the design root. Link the scope review, teaching plan, competency catalogue and each group from a concise README.
- [x] #2 curriculum/ holds the schedule, scope, competencies and SWP evidence. assessment/ holds grading and final project documents. delivery/ covers collaboration, lab lifecycle, reference materials and Gym requirements.
- [x] #3 topics/ keeps engineering topics flat, pilots/week7/ groups the pilot data, guide, workload analysis and simulation, and decisions/ retains its structure.
- [x] #4 tools/ contains renderers, template, tests and usage instructions. Generated reviews stay beside their inputs and existing course content is preserved.
- [x] #5 Repository and generated links resolve after the moves. Both renderers pass --check and competency tests pass from the repository root.
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Group files by purpose and move the detailed README guidance into curriculum and tools documents.
2. Update relative links, renderer paths and commands, then regenerate reviews.
3. Verify local links, renderer checks and competency tests from the root.
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Kept README.md and handoff.md at the design root. Moved the teaching principles, examples and planning history into curriculum/overview.md and the editing and validation instructions into tools/README.md so instructors can start with a short index.

Grouped grading and final project rules under assessment/, operational guidance under delivery/ and engineering notes directly under topics/. Kept the decision records in place and updated their links. Grouped the week 7 guide, data, workload analysis and simulation under pilots/week7/.

The renderers resolve paths from their location in tools/. Topic links in curriculum/scope.toml are relative to the generated scope review. Links embedded in week7.toml and the pilot renderer are relative to the pilot guide. Regenerated curriculum/scope.md, curriculum/competencies.html and pilots/week7/week7.md beside their inputs.

Verified from the repository root with Python 3.13.12.

- `python3 -B design/tools/render_scope.py --check` passed.
- `python3 -B design/tools/render_competencies.py --check` passed.
- `python3 -B design/tools/test_competencies.py` passed all six tests.
- `python3 -B design/pilots/week7/simulate_week7.py` completed successfully.
- Checked 699 local link occurrences in Markdown, TOML and HTML with the meetings and external materials present in this checkout.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Grouped course design files by purpose and shortened the instructor entry point. Regenerated the scope review, pilot guide and offline catalogue beside their inputs. Both renderer checks and all six competency tests passed from the repository root. Local links resolved with the meetings and external materials available in this checkout.
<!-- SECTION:FINAL_SUMMARY:END -->
