---
id: TASK-2
title: Group design files by purpose and simplify navigation
status: To Do
assignee: []
created_date: '2026-12-17T11:35:08Z'
labels: []
dependencies: []
references:
  - design/README.md
type: chore
ordinal: 2000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
The flat design directory mixes teaching topics, course policy, pilot materials and tooling. Instructors need an obvious starting point, and contributors need to find the inputs behind generated reviews.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [ ] #1 Keep README.md and handoff.md at the design root. Link the scope review, teaching plan, competency catalogue and each group from a concise README.
- [ ] #2 curriculum/ holds the schedule, scope, competencies and SWP evidence. assessment/ holds grading and final project documents. delivery/ covers collaboration, lab lifecycle, reference materials and Gym requirements.
- [ ] #3 topics/ keeps engineering topics flat, pilots/week7/ groups the pilot data, guide, workload analysis and simulation, and decisions/ retains its structure.
- [ ] #4 tools/ contains renderers, template, tests and usage instructions. Generated reviews stay beside their inputs and existing course content is preserved.
- [ ] #5 Repository and generated links resolve after the moves. Both renderers pass --check and competency tests pass from the repository root.
<!-- AC:END -->
